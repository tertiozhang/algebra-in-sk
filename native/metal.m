/* Objective-C is confined to Metal setup, synchronization and shared buffers. */
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include "table.h"
#include <stdio.h>
#include <string.h>

@interface SKDevice : NSObject
@property(nonatomic,strong) id<MTLDevice> device;
@property(nonatomic,strong) id<MTLCommandQueue> queue;
@property(nonatomic,strong) id<MTLComputePipelineState> pipeline;
@property(nonatomic,strong) id<MTLBuffer> nodes, roots, out;
@end
@implementation SKDevice
@end

sk_gpu sk_gpu_open(void) {
    @autoreleasepool {
        SKDevice *ctx = [SKDevice new];
        ctx.device = MTLCreateSystemDefaultDevice();
        if (!ctx.device) return NULL;
        ctx.queue = [ctx.device newCommandQueue];
        NSError *err = nil;
        NSString *source = @
#include "probe.inc"
        ;
        id<MTLLibrary> library = [ctx.device newLibraryWithSource:source options:nil error:&err];
        id<MTLFunction> fn = [library newFunctionWithName:@"tables"];
        if (fn) ctx.pipeline = [ctx.device newComputePipelineStateWithFunction:fn error:&err];
        if (!ctx.pipeline || !ctx.queue) {
            if (err) fprintf(stderr,"Metal: %s\n",err.localizedDescription.UTF8String);
            return NULL;
        }
        return (__bridge_retained void *)ctx;
    }
}

void sk_gpu_close(sk_gpu context) {
    if (context) CFRelease(context);
}

static id<MTLBuffer> buffer(SKDevice *ctx, id<MTLBuffer> old, size_t size) {
    if (old.length >= size) return old;
    if (size > ctx.device.maxBufferLength) return nil;
    return [ctx.device newBufferWithLength:size options:MTLResourceStorageModeShared];
}

/* GPU stack overflow is a request to restart this candidate on the CPU.
   Replay with the same substitution, including a bare S or K. */
static int replay(const sk_batch *b, uint32_t *count, sk_id slot, sk_id value) {
    uint32_t n=0;
    for (uint32_t i=0;i<b->count;i++) n += (b->out[i]&255)==SK_RETRY;
    if (count) *count+=n;
    if (!n) return 1;
    uint32_t *ids=malloc(2*(size_t)n*sizeof(*ids));
    if (!ids) return 0;
    uint32_t j=0;
    for (uint32_t i=0;i<b->count;i++) if ((b->out[i]&255)==SK_RETRY) ids[j++]=b->roots[i];
    sk_batch retry={b->pool,b->false_term,ids,n,ids+n,b->boundary};
    int ok=sk_cpu_grid(&retry,slot,&value,1,0);
    j=n;
    if (ok) {
        for (uint32_t i=0;i<b->count;i++) if ((b->out[i]&255)==SK_RETRY) b->out[i]=ids[j++];
    }
    free(ids);
    return ok;
}

uint32_t *sk_gpu_grid(sk_gpu context, const sk_batch *b, sk_id slot,
                      const sk_id *variants, unsigned rows, uint32_t *retries) {
    @autoreleasepool {
        if (retries) *retries=0;
        if (!context || !sk_valid_grid(b,slot,variants,rows) || !b->count) return NULL;
        SKDevice *ctx = (__bridge SKDevice *)context;
        size_t bytes=b->pool->count*sizeof(sk_node), count=b->count*sizeof(sk_id);
        ctx.nodes = buffer(ctx,ctx.nodes,bytes);
        ctx.roots = buffer(ctx,ctx.roots,count);
        ctx.out = buffer(ctx,ctx.out,count*rows);
        if (!ctx.nodes || !ctx.roots || !ctx.out) return 0;
        memcpy(ctx.nodes.contents,b->pool->nodes,bytes);
        memcpy(ctx.roots.contents,b->roots,count);
        id<MTLCommandBuffer> cmd = [ctx.queue commandBuffer];
        id<MTLComputeCommandEncoder> enc = [cmd computeCommandEncoder];
        if (!cmd || !enc) return 0;
        uint32_t config[5]={b->pool->count,b->false_term,slot,b->count,b->boundary};
        [enc setComputePipelineState:ctx.pipeline];
        [enc setBuffer:ctx.nodes offset:0 atIndex:0];
        [enc setBuffer:ctx.roots offset:0 atIndex:1];
        [enc setBuffer:ctx.out offset:0 atIndex:2];
        [enc setBytes:config length:sizeof(config) atIndex:3];
        [enc setBytes:variants length:rows*sizeof(sk_id) atIndex:4];
        NSUInteger width=MIN(64u,ctx.pipeline.maxTotalThreadsPerThreadgroup);
        [enc dispatchThreads:MTLSizeMake(b->count,rows,1)
            threadsPerThreadgroup:MTLSizeMake(width,1,1)];
        [enc endEncoding];
        [cmd commit];
        [cmd waitUntilCompleted];
        if (cmd.status != MTLCommandBufferStatusCompleted) {
            fprintf(stderr,"Metal: %s\n",cmd.error.localizedDescription.UTF8String);
            return 0;
        }
        uint32_t *out=ctx.out.contents;
        sk_batch row=*b;
        for (unsigned j=0;j<rows;j++) {
            row.out=out+(size_t)j*b->count;
            if (!replay(&row,retries,slot,variants[j])) return NULL;
        }
        return out;
    }
}

int sk_gpu_tables(sk_gpu context, const sk_batch *b, uint32_t *retries) {
    if (retries) *retries=0;
    if (!context || !b) return 0;
    sk_id dummy=0;
    if (!b->count) return sk_valid_grid(b,SK_NONE,&dummy,1);
    uint32_t *out=sk_gpu_grid(context,b,SK_NONE,&dummy,1,retries);
    if (!out) return 0;
    memcpy(b->out,out,b->count*sizeof(*out));
    return 1;
}
