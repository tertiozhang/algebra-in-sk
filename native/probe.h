/* One bounded head machine, compiled as C11 and as Metal Shading Language.
   The GPU can replace one application node per row without changing rules.
   Code 18 requests a CPU replay with more scratch space. */
#ifdef __METAL_VERSION__
#include <metal_stdlib>
using namespace metal;
typedef uint word;
typedef struct { uint left, right; } sk_node;
typedef uint2 cell;
#define SHARED device const
#define LOCAL thread
#else
typedef uint32_t word;
typedef struct { word x,y; } cell;
#define SHARED const
#define LOCAL
#endif

#if defined(__METAL_VERSION__) || defined(SK_SAMPLING)
#define NARGS 48
#else
#define NARGS 1024
#endif
#define NTEMP 64

static inline word table_bounded(SHARED sk_node *nodes, word base, word root, word ff,
                                 word slot, word replacement, word archive,
                                 word limit, LOCAL cell *tmp) {
    word args[NARGS];
    word cost=0, mask=0;
    for (word probe=0; probe<4; ++probe) {
        // S=0 K=1 L=2 R=3, then application nodes. Top of stack is a.
        args[0]=3; args[1]=2;
        args[2]=(probe & 1) ? 1 : ff;
        args[3]=(probe & 2) ? 1 : ff;
        word n=4, used=0, t=root;
        for (word step=0;;) {
            while (t>=4 && t<0x80000000u) {
                // Substitution is syntax, never a contraction or stack push.
                if (t==slot) { t=replacement; continue; }
                if (n==NARGS) return (cost<<8)|18;
                if (t<base) {
                    sk_node node=nodes[t];
                    args[n++]=node.right;
                    t=node.left;
                } else {
                    cell a=tmp[t-base];
                    args[n++]=a.y;
                    t=a.x;
                }
            }
            if (!n && (t==2 || t==3)) {
                mask=2*mask+(t==2);
                break;
            }
            // Inspecting the final head costs no contraction. Only the
            // historical search counted a last-step stuck head as unknown.
            if (t>1 || n<(t==1 ? 2u : 3u))
                return (cost<<8)|(archive && step==limit ? 17u : 16u);
            if (step==limit) return (cost<<8)|17;
            ++cost;
            ++step;
            word x=args[--n];
            word y=args[--n];
            if (t==0) {
                if (used==limit) return (cost<<8)|18;
                word z=args[--n];
                tmp[used].x=y;
                tmp[used].y=z;
                args[n++]=base+used++;
                args[n++]=z;
            }
            t=x;
        }
    }
    return (cost<<8)|mask;
}

static inline word table64(SHARED sk_node *nodes, word base, word root, word ff,
                           word slot, word replacement, word archive) {
    cell tmp[NTEMP];
    return table_bounded(nodes,base,root,ff,slot,replacement,archive,NTEMP,tmp);
}

#ifdef __METAL_VERSION__
kernel void tables(device const sk_node *nodes [[buffer(0)]],
                   device const uint *roots [[buffer(1)]],
                   device uint *out [[buffer(2)]],
                   constant uint *config [[buffer(3)]],
                   constant uint *variants [[buffer(4)]],
                   uint2 i [[thread_position_in_grid]]) {
    out[i.y*config[3]+i.x]=table64(nodes, config[0], roots[i.x], config[1],
                                   config[2], variants[i.y], config[4]);
}
#endif
