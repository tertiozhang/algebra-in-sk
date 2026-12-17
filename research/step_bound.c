/* A lower bound for repeated pointwise composition. A closed fragment
   at the head can choose any of five actions, independently on each use.
   Every real execution has a relaxed execution of at most the same cost.
   See step_balance.md for the proof. */
#include <stdio.h>

enum { N=3, LIMIT=4+5*N, MAX_ARGS=N+1+2*LIMIT, INF=LIMIT+1, HOLE=0, A=1, B=2 };
typedef struct node {
    int head, arity;
    unsigned mask;
    const struct node *left, *right;
} node;
typedef const node *term;
static const node hole={HOLE,0,0,NULL,NULL};
static node atom[N+4];
static unsigned need[N+4];
static int arity[N+4], child[N+4][N+1];
static unsigned long long branches;

static node join(term f, term x) {
    return (node){f->head,f->arity+1,f->mask | x->mask,f,x};
}

/* First argument on top. Each target head determines its argument list
   in these examples. Return the least cost within fuel, or INF. */
static int cost(term t, term const *args, int n, int goal, int fuel) {
    if (fuel<0 || t->arity+n>arity[goal]+2*fuel) return INF;
    if (t->head!=HOLE && (t->head!=goal || t->arity+n!=arity[goal])) return INF;
    term stack[MAX_ARGS+1];
    for (int i=0;i<n;++i) stack[i]=args[i];
    while (t->left) {
        stack[n++]=t->right;
        t=t->left;
    }
    if (t->head!=HOLE) {
        int spent=0;
        for (int i=0;i<n;++i) {
            spent+=cost(stack[n-1-i],NULL,0,child[goal][i],fuel-spent);
            if (spent>fuel) return INF;
        }
        return spent;
    }
    if (!fuel || !n) return INF;
    unsigned mask=0;
    for (int i=0;i<n;++i) mask |= stack[i]->mask;
    if ((mask & need[goal])!=need[goal]) return INF;
    ++branches;
    term x=stack[n-1];
    node pair;
    int best=INF, v;
    if (n>=2) {
        term y=stack[n-2];
        v=cost(x,stack,n-2,goal,fuel-1); /* K x y */
        if (v<best) best=v;
        if (n>=3) {
            term z=stack[n-3];
            pair=join(y,z);
            stack[n-3]=&pair;
            stack[n-2]=z;
            v=cost(x,stack,n-1,goal,fuel-1); /* S x y z */
            if (v<best) best=v;
            stack[n-3]=z;
        }
        pair=join(x,y);
        stack[n-2]=&pair;
        stack[n-1]=y;
        v=cost(&hole,stack,n,goal,fuel-1); /* S ? x y */
        if (v<best) best=v;
        stack[n-2]=y;
    }
    v=cost(&hole,stack,n-1,goal,fuel-1); /* K ? x */
    if (v<best) best=v;
    pair=join(&hole,x);
    stack[n-1]=&pair;
    stack[n]=x;
    v=cost(&hole,stack,n+1,goal,fuel-1); /* S ? ? x */
    if (v<best) best=v;
    return best==INF ? INF : best+1;
}

static int run(int k, int fuel) {
    term stack[N+3];
    for (int i=0;i<k+3;++i) {
        int j=A+i;
        need[j]=1u<<j;
        atom[j]=(node){j,0,need[j],NULL,NULL};
        stack[k+2-i]=&atom[j];
    }
    arity[A]=arity[B]=k+1;
    for (int i=0;i<=k;++i) {
        child[B][i]=B+1+i;
        child[A][i]=i==k ? B : B+1+i;
        need[B] |= need[B+1+i];
    }
    need[A] |= need[B];
    branches=0;
    return cost(&hole,stack,k+3,A,fuel);
}

int main(void) {
    for (int k=0;k<=N;++k) {
        int bound=4+5*k;
        int below=run(k,bound-1);
        if (below!=INF) return 1;
        printf("level %d: excluded through %d steps (%llu branches)\n",k,bound-1,branches);
        fflush(stdout);
        if (run(k,bound)!=bound) return 1;
        printf("matched at %d (%llu branches)\n",bound,branches);
    }
    return 0;
}
