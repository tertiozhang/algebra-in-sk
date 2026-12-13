#include "dispatch.h"
#include <time.h>
#include <unistd.h>

/* Sample the actual head machine, with the same scratch limits as Metal. */
#define SK_SAMPLING
#include "probe.h"

#if defined(__APPLE__) && !defined(SK_NO_METAL)
#define USE_METAL 1
static double now_ms(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC,&t);
    return t.tv_sec*1000.0+t.tv_nsec*1e-6;
}
#endif

void sk_close(sk_session *s) {
#ifdef USE_METAL
    sk_gpu_close(s->gpu);
#endif
    *s=(sk_session){0};
}

/* Midpoints of disjoint intervals, with a different offset per row.
   Sampling is deterministic, never charged against a candidate's budget. */
static int prefer_gpu(const sk_batch *b, sk_id slot, const sk_id *variants,
                      unsigned rows, sk_run *r) {
    uint64_t count=(uint64_t)b->count*rows;
    if (count<1024) { r->reason="small"; return 0; }
    unsigned cols=128/rows;
    if (!cols) cols=1;
    if (cols>b->count) cols=b->count;
    uint64_t cost=0;
    for (unsigned j=0;j<rows;j++) {
        unsigned offset=(j*157+128)%256;
        for (unsigned k=0;k<cols;k++) {
            uint32_t i=(uint64_t)(256*k+offset)*b->count/(256*cols);
            uint32_t v=table64(b->pool->nodes,b->pool->count,b->roots[i],
                               b->false_term,slot,variants[j],b->boundary);
            r->samples++;
            if ((v&255)==SK_RETRY) r->overflows++;
            cost+=v>>8;
        }
    }
    r->estimated_steps=count*cost/r->samples;
    // Replay may be more expensive than running the entire job on the CPU.
    if (r->overflows*32>=r->samples) { r->reason="stack"; return 0; }
    // Conservative crossover estimates for a fresh pipeline on the M5.
    // Uniformly long paths amortize startup with fewer candidates.
    uint64_t threshold=cost>=40*r->samples ? 32000000 : 72000000;
    if (count<262144 || r->estimated_steps<threshold+2ULL*b->pool->count) {
        r->reason="cpu_cost";
        return 0;
    }
    r->reason="gpu_cost";
    return 1;
}

int sk_dispatch(sk_session *s,const sk_batch *b,sk_id slot,const sk_id *variants,
                unsigned rows,sk_backend requested,unsigned workers,sk_run *r) {
    sk_id dummy=0;
    if (!variants && slot==SK_NONE) variants=&dummy;
    if (!s || !r || workers>64 || (unsigned)requested>SK_METAL ||
        !sk_valid_grid(b,slot,variants,rows)) return 0;
    *r=(sk_run){.backend=SK_CPU,.reason="explicit",.values=b->out};
    if (!b->count) { r->reason="empty"; return 1; }
    int gpu=requested==SK_METAL ||
            (requested==SK_AUTO && !workers && prefer_gpu(b,slot,variants,rows,r));
    if (gpu) {
#ifdef USE_METAL
        if (!s->gpu && !s->unavailable) {
            double start=now_ms();
            s->gpu=sk_gpu_open();
            r->setup_ms=now_ms()-start;
            if (!s->gpu) s->unavailable=1;
        }
        if (s->gpu) {
            uint32_t *out=sk_gpu_grid(s->gpu,b,slot,variants,rows,&r->retries);
            if (out) {
                r->backend=SK_METAL;
                r->values=out;
                return 1;
            }
        }
#endif
        if (requested==SK_METAL) return 0;
        r->reason=s->gpu ? "metal_failed" : "metal_unavailable";
        r->retries=0;
    }
    uint64_t size=(uint64_t)b->count*rows;
    if (!workers) {
        if (requested==SK_AUTO && r->estimated_steps<80000 && !r->overflows)
            workers=1;
        else {
            long cores=sysconf(_SC_NPROCESSORS_ONLN);
            workers=cores<1 ? 1 : cores>64 ? 64 : (unsigned)cores;
        }
    }
    unsigned blocks=(unsigned)((size+511)/512);
    r->workers=workers>blocks ? blocks : workers;
    return sk_cpu_grid(b,slot,variants,rows,r->workers);
}
