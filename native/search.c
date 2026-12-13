/* Reproduce research/reuse/search.cpp, including the order of first hits.
   Generation and reporting stay serial. Only independent probes run in parallel. */
#include "dispatch.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

enum { COUNT=862118, MACRO=2 };
typedef struct { uint32_t x,y; } term;

static double now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC,&ts);
    return ts.tv_sec + ts.tv_nsec*1e-9;
}

static term *generate(unsigned atoms) {
    term *terms=calloc(COUNT,sizeof(*terms));
    if (!terms) exit(2);
    uint32_t start[32]={0,0,atoms}, n=atoms;
    for (unsigned k=2; n<COUNT; ++k) {
        for (unsigned i=1; i<k; ++i) {
            for (uint32_t a=start[i]; a<start[i+1]; ++a)
                for (uint32_t b=start[k-i]; b<start[k-i+1]; ++b) {
                    terms[n++]=(term){a,b};
                    if (n==COUNT) return terms;
                }
        }
        start[k+1]=n;
    }
    return terms;
}

static void show(const term *t, uint32_t i, unsigned atoms) {
    if (i<atoms) { putchar("SKM"[i]); return; }
    putchar('('); show(t,t[i].x,atoms); show(t,t[i].y,atoms); putchar(')');
}

static void expanded(const sk_pool *pool, sk_id t) {
    if (t<2) { putchar("SK"[t]); return; }
    putchar('(');
    expanded(pool,pool->nodes[t].left);
    expanded(pool,pool->nodes[t].right);
    putchar(')');
}

static void build(sk_pool *p, const term *terms, sk_id *ids, uint32_t i, uint32_t end) {
    for (; i<end; i++) {
        term t=terms[i];
        ids[i]=sk_app(p,ids[t.x],ids[t.y]);
        if (ids[i]==SK_NONE) exit(2);
    }
}

static void report(const sk_batch *b, const uint32_t *out, const term *plain, const term *terms, int macro) {
    uint32_t unknown=0, invalid=0, seen=(1u<<SK_STUCK)|(1u<<SK_UNKNOWN);
    unsigned long long cost=0;
    for (uint32_t i=0;i<COUNT;i++) {
        uint32_t w=out[i], mask=w&255;
        cost+=w>>8;
        unknown+=mask==SK_UNKNOWN;
        invalid+=mask==SK_STUCK;
        if (mask>SK_UNKNOWN) exit(3);
        if (!(seen&(1u<<mask))) {
            seen|=1u<<mask;
            printf("hit ");
            if (macro<0) printf("base"); else show(plain,macro,2);
            printf(" %u %u %llu ",mask,i+1,cost);
            show(terms,i,macro<0?2:3);
            putchar(' ');
            expanded(b->pool,b->roots[i]);
            putchar('\n');
        }
        if (i+1==1000 || i+1==10000 || i+1==100000 || i+1==COUNT) {
            printf("budget ");
            if (macro<0) printf("base"); else show(plain,macro,2);
            printf(" %u %llu %u %u\n",i+1,cost,unknown,invalid);
        }
    }
}

int main(int argc, char **argv) {
    unsigned workers=0;
    int per_row=0, check=0, selected=0;
    sk_backend mode=SK_AUTO;
    for (int i=1; i<argc; ++i) {
        if (!strcmp(argv[i],"--metal") || !strcmp(argv[i],"--metal-rows")) {
            mode=SK_METAL;
            per_row=!strcmp(argv[i],"--metal-rows");
            selected++;
        } else if (!strcmp(argv[i],"--cpu")) { mode=SK_CPU; selected++; }
        else if (!strcmp(argv[i],"--auto")) { mode=SK_AUTO; selected++; }
        else if (!strcmp(argv[i],"--check")) check=1;
        else if (!strcmp(argv[i],"-j") && i+1<argc) {
            char *end;
            unsigned long n=strtoul(argv[++i],&end,10);
            if (!*argv[i] || *end || n>64) return 2;
            workers=(unsigned)n;
            mode=SK_CPU;
            selected++;
        } else { fprintf(stderr,"Usage: %s [--auto | --cpu | -j 0..64 | --metal | --metal-rows] [--check]\n",argv[0]); return 2; }
    }
    if (selected>1) { fprintf(stderr,"Choose one backend option\n"); return 2; }
    double start=now(), elapsed=0, setup=0;
    sk_session session={0};
    sk_run run={0};
    term *plain=generate(2), *aug=generate(3);
    sk_id *ids=malloc(sizeof(*ids)*COUNT);
    uint32_t *out=malloc(sizeof(*out)*COUNT*16), *ref=check?malloc(sizeof(*ref)*COUNT):NULL;
    sk_pool p;
    if (!ids || !out || (check && !ref) || !sk_init(&p)) return 2;
    unsigned replayed=0;
    // All 16 substitutions use the same augmented DAG and enumeration order.
    sk_id choices[16];
    sk_id slot=SK_NONE, ff=SK_NONE;
    for (int macro=-1; macro<22; macro=(macro==-1?6:macro+1)) {
        const term *ts=macro<0?plain:aug;
        if (macro<0 || macro==6) {
            p.count=SK_FIRST;
            ids[0]=SK_S; ids[1]=SK_K;
            if (macro>=0) {
                build(&p,plain,ids,2,22);
                for (int j=0;j<16;j++) choices[j]=ids[6+j];
                slot=ids[MACRO]=sk_app(&p,SK_S,SK_K);
                if (slot==SK_NONE) return 2;
            }
            build(&p,ts,ids,macro<0?2:3,COUNT);
            ff=sk_app(&p,SK_S,SK_K);
            if (ff==SK_NONE) return 2;
        }
        sk_batch b={&p,ff,ids,COUNT,out,SK_ARCHIVE_64};
        if (macro<0 || macro==6 || per_row) {
            unsigned rows=macro<0 || per_row ? 1 : 16;
            const sk_id *v=macro<0 ? NULL : choices+(macro-6);
            double before=now();
            if (!sk_dispatch(&session,&b,slot,v,rows,mode,workers,&run)) {
                fprintf(stderr,"SK batch failed (%s)\n",mode==SK_METAL?"Metal requested":"CPU");
                sk_close(&session);
                return 2;
            }
            setup+=run.setup_ms/1000;
            elapsed+=now()-before-run.setup_ms/1000;
            replayed+=run.retries;
            fprintf(stderr,"rows=%u backend=%s workers=%u reason=%s estimated_steps=%llu\n",
                    rows,run.backend==SK_METAL?"metal":"cpu",run.workers,run.reason,
                    (unsigned long long)run.estimated_steps);
        }
        size_t row=macro<0 || per_row ? 0 : (size_t)(macro-6);
        const uint32_t *values=run.values+row*COUNT;
        // Only the pretty-printer needs a materialized substitution.
        if (macro>=0) p.nodes[slot]=p.nodes[choices[macro-6]];
        if (check) {
            // Independent expansion, with no shared substitution slot.
            sk_pool q;
            sk_id *roots=malloc(sizeof(*roots)*COUNT);
            if (!roots || !sk_init(&q)) return 2;
            roots[0]=SK_S; roots[1]=SK_K;
            if (macro>=0) {
                build(&q,plain,roots,2,macro+1);
                roots[MACRO]=roots[macro];
            }
            build(&q,ts,roots,macro<0?2:3,COUNT);
            sk_batch oracle={&q,sk_app(&q,SK_S,SK_K),roots,COUNT,ref,SK_ARCHIVE_64};
            if (!sk_tables(&oracle,1)) return 2;
            sk_destroy(&q);
            free(roots);
            for (unsigned i=0;i<COUNT;i++) if (ref[i]!=values[i]) {
                fprintf(stderr,"Mismatch at macro %d, rank %u: %u vs %u\n",macro,i+1,values[i],ref[i]);
                return 3;
            }
        }
        report(&b,values,plain,ts,macro);
    }
    sk_close(&session);
    sk_destroy(&p);
    free(plain); free(aug); free(ids); free(out); free(ref);
    fprintf(stderr,"setup_ms=%.3f batch_ms=%.3f total_ms=%.3f retries=%u candidates=%u\n",
            1000*setup,1000*elapsed,1000*(now()-start),replayed,17*COUNT);
    return 0;
}
