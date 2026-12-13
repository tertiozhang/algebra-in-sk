#ifndef SK_DISPATCH_H
#define SK_DISPATCH_H
#include "table.h"

typedef enum { SK_AUTO, SK_CPU, SK_METAL } sk_backend;
/* Zero-initialize one session per caller. Do not share across threads. */
typedef struct { void *gpu; int unavailable; } sk_session;
typedef struct {
    sk_backend backend;
    const char *reason;
    unsigned workers, samples, overflows;
    uint32_t retries;
    uint64_t estimated_steps;
    double setup_ms;
    /* Points at batch.out on CPU or a shared GPU buffer until next dispatch
       or session close. Consume results before reusing the session. */
    const uint32_t *values;
} sk_run;

/* The caller reserves count * rows words at batch.out for CPU fallback.
   Pass SK_NONE, NULL, 1 for a single batch without substitutions. */
int sk_dispatch(sk_session *session, const sk_batch *batch, sk_id slot,
                const sk_id *variants, unsigned rows, sk_backend requested,
                unsigned workers, sk_run *run);
void sk_close(sk_session *session);
#endif
