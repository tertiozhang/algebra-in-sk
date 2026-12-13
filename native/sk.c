#include "sk.h"
#include <stdlib.h>

/* Bounds limit physical allocation and expansion of heavily shared normal
   trees. Exhaustion is an inconclusive observation, never a counterexample. */
#define MAX_ITEMS (UINT32_C(1) << 24)
#define MAX_VISITS (UINT64_C(1) << 27)

static void *grow(void *buf, uint32_t *cap, size_t size) {
    if (*cap >= MAX_ITEMS) return NULL;
    uint32_t n = *cap ? 2 * *cap : 64;
    void *next = realloc(buf, n * size);
    if (next) *cap = n;
    return next;
}

int sk_init(sk_pool *p) {
    *p = (sk_pool){0};
    p->nodes = grow(NULL, &p->capacity, sizeof(sk_node));
    if (!p->nodes) return 0;
    while (p->count < SK_FIRST) p->nodes[p->count++] = (sk_node){0};
    return 1;
}

void sk_destroy(sk_pool *p) {
    free(p->nodes);
    *p = (sk_pool){0};
}

static int valid(const sk_pool *p, sk_id x) {
    return x < p->count || (x >= SK_VAR && x != SK_NONE);
}

sk_id sk_app(sk_pool *p, sk_id left, sk_id right) {
    if (!valid(p,left) || !valid(p,right)) return SK_NONE;
    if (p->count == p->capacity) {
        sk_node *nodes = grow(p->nodes, &p->capacity, sizeof(sk_node));
        if (!nodes) return SK_NONE;
        p->nodes = nodes;
    }
    p->nodes[p->count] = (sk_node){left,right};
    return p->count++;
}

typedef struct { sk_node *v; uint32_t n, cap; } stack;
static int push(stack *s, sk_id a, sk_id b) {
    if (s->n == s->cap) {
        sk_node *v = grow(s->v, &s->cap, sizeof(sk_node));
        if (!v) return 0;
        s->v = v;
    }
    s->v[s->n++] = (sk_node){a,b};
    return 1;
}

/* Pop arguments from the left spine. Only when the head is stuck do we
   normalize its arguments, left to right. 'base' fences off outer arguments.
   S pushes a reference to z twice. The two occurrences still reduce separately. */
sk_result sk_stack(sk_pool *p, sk_id t, uint64_t fuel) {
    stack args = {0}, pending = {0};
    uint32_t base = 0;
    uint64_t n = 0, visits = 0;
    sk_status status = SK_RESOURCE;
    if (!valid(p,t)) goto done;
    for (;;) {
        while (sk_app_id(t)) {
            sk_node a = p->nodes[t];
            if (++visits > MAX_VISITS || !push(&args, a.right, t)) goto done;
            t = a.left;
        }
        uint32_t have = args.n - base;
        if ((t == SK_K && have >= 2) || (t == SK_S && have >= 3)) {
            if (n == fuel) { status = SK_TIMEOUT; goto done; }
            n++;
            sk_id x = args.v[--args.n].left, y = args.v[--args.n].left;
            if (t == SK_S) {
                sk_id z = args.v[--args.n].left;
                sk_id yz = sk_app(p,y,z);
                if (yz == SK_NONE) goto done;
                args.v[args.n++] = (sk_node){yz,SK_NONE};
                args.v[args.n++] = (sk_node){z,SK_NONE};
            }
            t = x;
            continue;
        }
        while (args.n == base) {
            if (!pending.n) { status = SK_OK; goto done; }
            sk_node parent = pending.v[--pending.n];
            base = parent.right;
            t = sk_app(p,parent.left,t);
            if (t == SK_NONE) goto done;
        }
        if (!push(&pending,t,base)) goto done;
        t = args.v[--args.n].left;
        base = args.n;
    }
done:
    free(args.v);
    free(pending.v);
    return (sk_result){status,status == SK_OK ? t : SK_NONE,n};
}

/* Independent preorder matcher. A frame holds an original parent and,
   when visiting its right child, the completed left child. A contraction
   can create a new redex at most three left edges above it (arity of S).
   A right edge cannot change the already-normal head of its parent. */
sk_result sk_zipper(sk_pool *p, sk_id t, uint64_t fuel) {
    stack path = {0};
    uint64_t n = 0, visits = 0;
    sk_status status = SK_RESOURCE;
    if (!valid(p,t)) goto done;
    for (;;) {
        if (++visits > MAX_VISITS) goto done;
        if (sk_app_id(t)) {
            sk_id a = p->nodes[t].left, z = p->nodes[t].right;
            if (sk_app_id(a)) {
                sk_id b = p->nodes[a].left, y = p->nodes[a].right;
                if (b == SK_K || (sk_app_id(b) && p->nodes[b].left == SK_S)) {
                    if (n == fuel) { status = SK_TIMEOUT; goto done; }
                    n++;
                    if (b == SK_K) t = y;
                    else {
                        sk_id xz = sk_app(p,p->nodes[b].right,z);
                        sk_id yz = sk_app(p,y,z);
                        t = sk_app(p,xz,yz);
                        if (t == SK_NONE) goto done;
                    }
                    for (int j=0; j<3 && path.n; j++) {
                        sk_node f = path.v[path.n-1];
                        if (f.right != SK_NONE) break;
                        path.n--;
                        t = sk_app(p,t,p->nodes[f.left].right);
                        if (t == SK_NONE) goto done;
                    }
                    continue;
                }
            }
            if (!push(&path,t,SK_NONE)) goto done;
            t = a;
        } else {
            for (;;) {
                if (!path.n) { status = SK_OK; goto done; }
                sk_node *f = &path.v[path.n-1];
                sk_node node = p->nodes[f->left];
                if (f->right == SK_NONE) {
                    f->right = t;
                    t = node.right;
                    break;
                }
                t = (node.left == f->right && node.right == t)
                    ? f->left : sk_app(p,f->right,t);
                if (t == SK_NONE) goto done;
                path.n--;
            }
        }
    }
done:
    free(path.v);
    return (sk_result){status,status == SK_OK ? t : SK_NONE,n};
}

sk_result sk_checked(sk_pool *p, sk_id t, uint64_t fuel) {
    sk_result a = sk_stack(p,t,fuel);
    if (a.status == SK_RESOURCE) return a;
    uint32_t checkpoint = p->count;
    sk_result b = sk_zipper(p,t,fuel);
    stack todo = {0};
    if (b.status == SK_RESOURCE) a.status = SK_RESOURCE;
    else if (a.status != b.status || a.steps != b.steps) a.status = SK_MISMATCH;
    else if (a.status == SK_OK) {
        if (!push(&todo,a.root,b.root)) a.status = SK_RESOURCE;
        while (todo.n) {
            sk_node pair = todo.v[--todo.n];
            if (pair.left == pair.right) continue;
            if (!sk_app_id(pair.left) || !sk_app_id(pair.right)) {
                a.status = SK_MISMATCH;
                break;
            }
            sk_node l = p->nodes[pair.left], r = p->nodes[pair.right];
            if (!push(&todo,l.left,r.left) || !push(&todo,l.right,r.right)) {
                a.status = SK_RESOURCE;
                break;
            }
        }
    }
    free(todo.v);
    p->count = checkpoint;
    if (a.status != SK_OK) a.root = SK_NONE;
    return a;
}
