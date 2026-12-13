#include "dispatch.h"
#include <string.h>
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>

static void expect(sk_pool *p, sk_id t, sk_id result, uint64_t steps) {
    uint32_t start = p->count;
    sk_result r = sk_checked(p,t,steps);
    assert(r.status == SK_OK && r.root == result && r.steps == steps);
    if (steps) assert(sk_checked(p,t,steps-1).status == SK_TIMEOUT);
    p->count=start;
}

#ifdef TEST_METAL
static void check_grid(void) {
    sk_gpu gpu=sk_gpu_open();
    sk_pool p;
    assert(gpu && sk_init(&p));
    sk_id ff=sk_app(&p,SK_S,SK_K), kk=sk_app(&p,SK_K,SK_K);
    sk_id slot=sk_app(&p,SK_K,SK_K), deep=slot;
    for (unsigned i=0;i<80;i++) deep=sk_app(&p,deep,SK_K);
    sk_id roots[]={slot,deep,sk_app(&p,slot,slot)};
    uint32_t out[3], retries=0;
    sk_batch b={&p,ff,roots,3,out,SK_TERMINAL_FIRST};
    sk_id choices[]={ff,kk,SK_S}, cycle=slot;
    assert(!sk_gpu_grid(gpu,&b,slot,&cycle,1,NULL));
    assert(!sk_gpu_grid(gpu,&b,ff,choices,3,NULL));
    assert(!sk_gpu_grid(gpu,&b,slot,choices,0,NULL));
    uint32_t *grid=sk_gpu_grid(gpu,&b,slot,choices,3,&retries);
    assert(grid && retries==3 && grid[0]!=grid[3]);
    assert(p.nodes[slot].left==SK_K && p.nodes[slot].right==SK_K);
    for (unsigned i=0;i<3;i++) {
        assert(sk_cpu_grid(&b,slot,&choices[i],1,1));
        for (unsigned j=0;j<3;j++) assert(out[j]==grid[3*i+j]);
    }
    sk_destroy(&p);
    sk_gpu_close(gpu);
    puts("Metal substitutions, bounds and CPU replay passed");
}
#endif

static void check_dispatch(void) {
    sk_pool p;
    assert(sk_init(&p));
    sk_session session={0};
    sk_run run;
    sk_id ff=sk_app(&p,SK_S,SK_K), id=sk_app(&p,ff,SK_K);
    sk_id d=sk_app(&p,sk_app(&p,SK_S,id),id), omega=sk_app(&p,d,d);
    sk_id slot=sk_app(&p,SK_K,SK_K);
    enum { COLS=32768, ROWS=16 };
    sk_id *roots=malloc(COLS*sizeof(*roots)), choices[ROWS];
    uint32_t *data=malloc(COLS*ROWS*sizeof(*data));
    assert(roots && data);
    for (unsigned i=0;i<COLS;i++) roots[i]=slot;
    for (unsigned i=0;i<ROWS;i++) choices[i]=omega;
    sk_batch b={&p,ff,roots,COLS,data,SK_TERMINAL_FIRST};
    assert(!sk_dispatch(&session,&b,slot,&slot,1,SK_AUTO,0,&run));
    assert(!sk_dispatch(&session,&b,slot,NULL,1,SK_AUTO,0,&run));
    assert(!sk_dispatch(&session,&b,slot,choices,ROWS,SK_AUTO,65,&run));
    assert(sk_dispatch(&session,&b,slot,choices,ROWS,SK_AUTO,0,&run));
    assert(run.estimated_steps==64ULL*COLS*ROWS);
#ifdef TEST_METAL
    assert(run.backend==SK_METAL);
#else
    assert(run.backend==SK_CPU && !strcmp(run.reason,"metal_unavailable"));
#endif
    for (unsigned i=0;i<COLS*ROWS;i++)
        assert(run.values[i]==((64u<<8)|SK_UNKNOWN));
#ifdef SK_NO_METAL
    assert(!sk_dispatch(&session,&b,slot,choices,ROWS,SK_METAL,0,&run));
#endif
    for (unsigned i=0;i<ROWS;i++) choices[i]=SK_K;
    assert(sk_dispatch(&session,&b,slot,choices,ROWS,SK_AUTO,0,&run));
    assert(run.backend==SK_CPU && run.estimated_steps==10ULL*COLS*ROWS);
    assert(sk_dispatch(&session,&b,slot,choices,ROWS,SK_AUTO,1,&run));
    assert(run.workers==1 && !run.samples);
    sk_close(&session);
    free(data);
    free(roots);
    sk_destroy(&p);
    puts("Dispatch policy, substitutions and device availability passed");
}

int main(void) {
    check_dispatch();
#ifdef TEST_METAL
    check_grid();
#endif
    sk_pool p;
    assert(sk_init(&p));
    assert(sk_app(&p,p.count,0) == SK_NONE);
    assert(sk_app(&p,SK_K,SK_NONE) == SK_NONE);
    sk_id ff=sk_app(&p,SK_S,SK_K), id=sk_app(&p,ff,SK_K);
    expect(&p,sk_app(&p,id,SK_VAR),SK_VAR,2);
    sk_id deep=SK_VAR;
    for (unsigned j=0;j<100000;j++) deep=sk_app(&p,deep,SK_S);
    sk_id erased=sk_app(&p,sk_app(&p,SK_K,SK_L),deep);
    expect(&p,erased,SK_L,1);
    sk_result r=sk_checked(&p,deep,0);
    assert(r.status==SK_OK && r.steps==0);
    sk_id delta=sk_app(&p,sk_app(&p,SK_S,id),id);
    sk_id omega=sk_app(&p,delta,delta);
    assert(sk_checked(&p,omega,20000).status==SK_TIMEOUT);

    sk_id delayed=SK_K;
    for (unsigned i=0;i<67;i++) delayed=sk_app(&p,sk_app(&p,SK_K,delayed),omega);
    sk_id inputs[]={delayed,omega,SK_K,SK_S}, dummy=0;
    uint32_t values[4];
    sk_batch retry={&p,ff,inputs,4,values,SK_TERMINAL_FIRST};
    sk_retry_stats stats;
    assert(sk_tables(&retry,1));
    assert(values[0]==((64u<<8)|SK_UNKNOWN));
    assert(!sk_retry_unknown(&retry,SK_NONE,&dummy,1,SK_MAX_PROBE_STEPS+1,&stats));
    assert(sk_retry_unknown(&retry,SK_NONE,&dummy,1,256,&stats));
    assert(stats.replayed==2 && stats.decided==1 && stats.prior_steps==128);
    assert(values[0]==((278u<<8)|3) && values[1]==((256u<<8)|SK_UNKNOWN));
    assert(values[2]==((10u<<8)|3) && values[3]==((11u<<8)|SK_STUCK));
    /* The first probe gets stuck on the last permitted contraction. */
    sk_id a=sk_app(&p,SK_S,sk_app(&p,SK_S,SK_S));
    sk_id term=sk_app(&p,SK_S,sk_app(&p,sk_app(&p,a,SK_S),a));
    uint32_t label;
    sk_batch edge={&p,ff,&term,1,&label,SK_TERMINAL_FIRST};
    assert(sk_tables(&edge,1) && label==((64u<<8)|SK_STUCK));
    edge.boundary=SK_ARCHIVE_64;
    assert(sk_tables(&edge,1) && label==((64u<<8)|SK_UNKNOWN));
    assert(!sk_retry_unknown(&edge,SK_NONE,&dummy,1,65,&stats));

    sk_id base[]={SK_K,ff,sk_app(&p,sk_app(&p,SK_S,SK_S),SK_K),SK_VAR,omega,deep};
    enum { N=12347 };
    sk_id *data=malloc(3*N*sizeof(*data));
    assert(data);
    for (unsigned i=0;i<N;i++) data[i]=base[i%6];
    sk_batch b={&p,ff,data,N,data+N,SK_TERMINAL_FIRST};
    assert(sk_tables(&b,1));
    assert((b.out[0]&255)==3 && (b.out[1]&255)==5 && (b.out[2]&255)==1);
    assert((b.out[3]&255)==SK_STUCK && (b.out[4]&255)==SK_UNKNOWN);
    assert((b.out[5]&255)==SK_UNKNOWN);
    b.out=data+2*N;
    assert(sk_tables(&b,6));
    for (unsigned i=0;i<N;i++) assert(b.out[i]==data[N+i]);
    data[0]=p.count;
    assert(!sk_tables(&b,1));
    free(data);
    sk_destroy(&p);
    puts("C API, deep terms, timeout, thread and workspace checks passed");
}
