#ifndef ALGEBRA_SK_TABLE_H
#define ALGEBRA_SK_TABLE_H
#include "sk.h"

/* Four probes, 64 contractions each. A terminal head on the last step
   is conclusive. Only sk-search reproduces the old C++ timeout precedence.
   Low byte: 0..15 table, 16 stuck, 17 unknown. Upper bits: total cost. */
typedef enum { SK_TERMINAL_FIRST, SK_ARCHIVE_64 } sk_boundary;
enum { SK_STUCK = 16, SK_UNKNOWN = 17, SK_RETRY = 18 };
typedef struct {
    const sk_pool *pool;
    sk_id false_term;              /* (S K) in this pool */
    const sk_id *roots;
    uint32_t count;
    uint32_t *out;
    sk_boundary boundary;          /* zero selects terminal-first semantics */
} sk_batch;

/* workers=0 selects logical CPU count. Returns 0 if the batch is invalid. */
/* For a grid the output holds count * rows words, row-major. A variant
   is the ID of an existing term (including S or K) preceding the slot. */
int sk_valid_grid(const sk_batch *b, sk_id slot, const sk_id *variants, unsigned rows);
int sk_cpu_grid(const sk_batch *b, sk_id slot, const sk_id *variants, unsigned rows,
                unsigned workers);
int sk_tables(const sk_batch *b, unsigned workers);

/* Four costs share the upper 24 bits of one observation. */
#define SK_MAX_PROBE_STEPS ((UINT32_MAX >> 8) / 4)
typedef struct { uint32_t replayed, decided; uint64_t prior_steps; } sk_retry_stats;
/* Requires terminal-first results in b->out, copied from Metal if needed. */
int sk_retry_unknown(const sk_batch *b, sk_id slot, const sk_id *variants,
                     unsigned rows, unsigned limit, sk_retry_stats *stats);

#ifdef __APPLE__
/* One Metal context per caller. Reuse across batches to amortize compilation.
   Retries are rerun in full on CPU before returning. */
typedef void *sk_gpu;
sk_gpu sk_gpu_open(void);
void sk_gpu_close(sk_gpu context);
/* One column per candidate, one row per substitution at slot. Use a separate slot from false_term. Returns the
   row-major shared output (valid until next dispatch or close), or NULL. */
uint32_t *sk_gpu_grid(sk_gpu context, const sk_batch *b, sk_id slot,
                      const sk_id *variants, unsigned rows, uint32_t *retries);
int sk_gpu_tables(sk_gpu context, const sk_batch *b, uint32_t *retries);
#endif
#endif
