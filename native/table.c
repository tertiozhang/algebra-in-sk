#include "table.h"
#include <pthread.h>
#include <stdlib.h>
#include <stdatomic.h>
#include <unistd.h>
#include "probe.h"

enum { CHUNK = 512, MAX_WORKERS = 64 };

typedef struct {
    const sk_batch *batch;
    sk_id slot;
    const sk_id *variants;
    size_t size;
    _Atomic size_t next;
} work;

static void *worker(void *data) {
    work *w = data;
    const sk_batch *b = w->batch;
    for (;;) {
        size_t i = atomic_fetch_add_explicit(&w->next,CHUNK,memory_order_relaxed);
        if (i>=w->size) return NULL;
        size_t end=i+CHUNK;
        if (end>w->size) end=w->size;
        while (i<end) {
            size_t row=i/b->count, col=i%b->count;
            sk_id value=w->variants[row];
            for (; i<end && col<b->count; i++,col++) {
                uint32_t r=table64(b->pool->nodes,b->pool->count,b->roots[col],
                                   b->false_term,w->slot,value,b->boundary);
                b->out[i]=(r&255)==SK_RETRY ? (r&~255u)|SK_UNKNOWN : r;
            }
        }
    }
}

int sk_valid_grid(const sk_batch *b, sk_id slot, const sk_id *variants, unsigned rows) {
    if (!b || !b->pool || !b->pool->nodes || !b->roots || !b->out) return 0;
    if (b->boundary!=SK_TERMINAL_FIRST && b->boundary!=SK_ARCHIVE_64) return 0;
    if (!sk_app_id(b->false_term) || b->false_term >= b->pool->count) return 0;
    if (!variants || !rows || rows>256 || b->count>UINT32_MAX/rows) return 0;
    if (slot!=SK_NONE) {
        if (!sk_app_id(slot) || slot==b->false_term || slot>=b->pool->count) return 0;
        for (unsigned j=0;j<rows;j++) if (variants[j]>=slot) return 0;
    } else if (rows!=1) return 0;
    sk_node f = b->pool->nodes[b->false_term];
    if (f.left != SK_S || f.right != SK_K) return 0;
    for (uint32_t i=0; i<b->count; ++i) {
        sk_id t = b->roots[i];
        if (t==SK_NONE || (sk_app_id(t) && t>=b->pool->count)) return 0;
    }
    return 1;
}

int sk_tables(const sk_batch *b, unsigned workers) {
    sk_id dummy=0;
    return sk_cpu_grid(b,SK_NONE,&dummy,1,workers);
}

int sk_cpu_grid(const sk_batch *b, sk_id slot, const sk_id *variants, unsigned rows,
                unsigned workers) {
    if (!sk_valid_grid(b,slot,variants,rows)) return 0;
    if (!b->count) return 1;
    if (!workers) {
        long cores = sysconf(_SC_NPROCESSORS_ONLN);
        workers = cores > 0 ? (unsigned)cores : 1;
    }
    if (workers > MAX_WORKERS) workers = MAX_WORKERS;
    size_t size=(size_t)b->count*rows;
    unsigned blocks = 1 + (size-1)/CHUNK;
    if (workers > blocks) workers = blocks;
    work w = {b,slot,variants,size,0};
    pthread_t threads[MAX_WORKERS-1];
    unsigned started=0;
    while (started+1<workers && !pthread_create(&threads[started],NULL,worker,&w))
        started++;
    worker(&w);
    for (unsigned i=0; i<started; i++) pthread_join(threads[i],NULL);
    return 1;
}

/* Optional replay of only the inconclusive cells, from the original terms.
   Preserve decided cells, row order and the cost of the last attempt. */
int sk_retry_unknown(const sk_batch *b, sk_id slot, const sk_id *variants,
                     unsigned rows, unsigned limit, sk_retry_stats *stats) {
    if (!stats || !b || b->boundary==SK_ARCHIVE_64 || limit<=64 || limit>SK_MAX_PROBE_STEPS ||
        !sk_valid_grid(b,slot,variants,rows)) return 0;
    *stats=(sk_retry_stats){0};
    cell *scratch=NULL;
    for (unsigned j=0;j<rows;j++) {
        uint32_t *row=b->out+(size_t)j*b->count;
        for (uint32_t i=0;i<b->count;i++) {
            if ((row[i]&255)!=SK_UNKNOWN) continue;
            if (!scratch) {
                scratch=malloc((size_t)limit*sizeof(*scratch));
                if (!scratch) return 0;
            }
            stats->replayed++;
            stats->prior_steps+=row[i]>>8;
            uint32_t result=table_bounded(b->pool->nodes,b->pool->count,b->roots[i],
                                          b->false_term,slot,variants[j],b->boundary,limit,scratch);
            if ((result&255)==SK_RETRY) result=(result&~255u)|SK_UNKNOWN;
            if ((result&255)!=SK_UNKNOWN) stats->decided++;
            row[i]=result;
        }
    }
    free(scratch);
    return 1;
}
