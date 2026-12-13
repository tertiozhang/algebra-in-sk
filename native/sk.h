#ifndef ALGEBRA_SK_H
#define ALGEBRA_SK_H

#include <stdint.h>
#include <stddef.h>

/* Terms are immutable. A new pool has four reserved slots. All other atoms
   have their high bit set. Children always precede their parent in a pool. */
typedef uint32_t sk_id;
enum { SK_S, SK_K, SK_L, SK_R, SK_FIRST };
#define SK_VAR UINT32_C(0x80000000)
#define SK_NONE UINT32_MAX
typedef struct { sk_id left, right; } sk_node;
typedef struct { sk_node *nodes; uint32_t count, capacity; } sk_pool;
typedef enum { SK_OK, SK_TIMEOUT, SK_RESOURCE, SK_MISMATCH } sk_status;
typedef struct { sk_status status; sk_id root; uint64_t steps; } sk_result;

static inline int sk_app_id(sk_id i) { return i >= SK_FIRST && i < SK_VAR; }
int sk_init(sk_pool *pool);
void sk_destroy(sk_pool *pool);
sk_id sk_app(sk_pool *p, sk_id left, sk_id right);

/* Terms must be built with sk_app in this pool. The first call below
   computes full normal form. The second runs a separate zipper traversal.
   sk_checked compares termination, step counts and structural equality.
   Save count and restore it to discard scratch nodes after consuming a result. */
sk_result sk_stack(sk_pool *p, sk_id term, uint64_t fuel);
sk_result sk_zipper(sk_pool *p, sk_id term, uint64_t fuel);
sk_result sk_checked(sk_pool *p, sk_id term, uint64_t fuel);

#endif
