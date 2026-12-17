/* Cross-check the s=8 run by visiting every sorted 9-tuple.
   Keep the subset-sum polynomial of the first eight coefficients. */
#include <stdio.h>
enum { P=101 };
static int a[9], ways[9][257], basis[8][8], rank;
static unsigned long long tuples, tested, hits;

static int gcd(int x, int y) { return y ? gcd(y,x%y) : x; }

/* Independent rank test by eliminating against earlier pivot rows.
   The last column is determined by the other columns. */
static void add(int mask) {
    int v[8];
    for (int j=0; j<8; ++j) v[j] = mask>>j & 1 ? 1 : -1;
    for (int i=7; i>=0; --i) {
        if (!v[i]) continue;
        if (!basis[i][i]) {
            for (int j=0; j<=i; ++j) basis[i][j]=v[j];
            ++rank;
            return;
        }
        for (int j=0; j<i; ++j) v[j]=(v[j]*basis[i][i]-v[i]*basis[i][j])%P;
    }
}

static void signs(int d, int t, int mask) {
    if (!d) {
        add(mask);
        return;
    }
    --d;
    if (ways[d][t]) signs(d,t,mask);
    if (t>=a[d] && ways[d][t-a[d]]) signs(d,t-a[d],mask | (1<<d));
}

static void visit(int d, int sum, int lo, int g) {
    if (d==8) {
        for (int z=lo; z<=32; ++z) {
            ++tuples;
            int t=(sum+z)/2;
            if ((sum+z)%2 || ways[d][t]<8 || gcd(g,z)!=1) continue;
            ++tested;
            rank=0;
            for (int i=0; i<8; ++i) basis[i][i]=0;
            signs(8,t,0);
            if (rank<8) continue;
            ++hits;
            for (int i=0; i<8; ++i) printf("%d ",a[i]);
            printf("%d\n",z);
        }
        return;
    }
    for (int z=lo; z<=32; ++z) {
        a[d]=z;
        for (int j=0; j<=256; ++j)
            ways[d+1][j]=ways[d][j]+(j<z ? 0 : ways[d][j-z]);
        visit(d+1,sum+z,z,gcd(g,z));
    }
}

int main(void) {
    ways[0][0]=1;
    visit(0,0,1,0);
    fprintf(stderr,"s=8 tuples=%llu rank checks=%llu circuits=%llu\n",tuples,tested,hits);
    return ferror(stdout) ? 1 : 0;
}
