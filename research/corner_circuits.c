/* Optional full enumeration for corner_probes.py, 3 through 8 readings.
   Enumerate coefficients of dependencies, not sign matrices.  The final
   two coefficients are solved from two subset sums of the prefix. */
#include <stdint.h>
#include <stdio.h>

enum { LIMIT = 8, MOD = 37, MAX_SUM = 7*32, MASKS = 1 << 7 };
static const int bound[] = {0,1,1,1,2,3,6,14,32};
static int s, coef[LIMIT+1], inverse[MOD];
static int count[MAX_SUM+1], sets[MAX_SUM+1][MASKS];
static unsigned long long prefixes, tested, hits;

static int gcd(int a, int b) {
    while (b) {
        int z = a % b;
        a = b;
        b = z;
    }
    return a;
}

/* Fix the last sign to -1, then drop that column. Every square
   s-minor is a multiple of 2^(s-1) with quotient at most 32 in absolute
   value. Thus rank s modulo 37 is equivalent to rank s over Q. */
static int independent(int i, int j) {
    int basis[LIMIT][LIMIT] = {{0}}, rank = 0;
    for (int side=0; side<2; ++side) {
        int t = side ? j : i;
        for (int k=0; k<count[t]; ++k) {
            int mask = sets[t][k] | ((1-side) << (s-1));
            int row[LIMIT];
            for (int d=0; d<s; ++d)
                row[d] = (mask >> d) & 1 ? MOD-1 : 1;
            for (int d=0; d<s; ++d) {
                int a = row[d];
                if (!a) continue;
                if (!basis[d][d]) {
                    for (int q=d; q<s; ++q)
                        basis[d][q] = row[q]*inverse[a] % MOD;
                    if (++rank == s) return 1;
                    break;
                }
                for (int q=d+1; q<s; ++q)
                    row[q] = (row[q]+(MOD-a)*basis[d][q]) % MOD;
            }
        }
    }
    return 0;
}

static void solve(int sum, int g) {
    ++prefixes;
    if (g!=1) return; /* g divides i,j and hence a,b */
    int z = coef[s-2];
    /* prefix sum minus twice a subset sum is A+b or A-b, where
       z <= b <= A <= bound. Therefore b=j-i and A=sum-i-j. */
    int start = sum > 2*bound[s] ? (sum-2*bound[s]+1)/2 : 0;
    for (int i=start; i+z<=sum/2; ++i) {
        if (!count[i]) continue;
        int lo = i+z;
        if (lo < sum-i-bound[s]) lo = sum-i-bound[s];
        for (int j=lo; j<=sum/2; ++j) {
            if (!count[j] || count[i]+count[j]<s) continue;
            int b = j-i, a = sum-i-j;
            ++tested;
            if (!independent(i,j)) continue;
            ++hits;
            for (int d=0; d<s-1; ++d) printf("%d ",coef[d]);
            printf("%d %d\n",b,a);
        }
    }
}

static void extend(int depth, int sum, int low, int g) {
    if (depth == s-1) {
        solve(sum,g);
        return;
    }
    for (int x=low; x<=bound[s]; ++x) {
        coef[depth] = x;
        /* Descend so an entry added for x cannot be used twice. */
        for (int t=sum; t>=0; --t)
            for (int k=0; k<count[t]; ++k)
                sets[t+x][count[t+x]++] = sets[t][k] | (1<<depth);
        extend(depth+1,sum+x,x,gcd(g,x));
        for (int t=0; t<=sum; ++t)
            count[t+x] -= count[t];
    }
}

int main(int argc, char **argv) {
    if (argc!=2 || argv[1][0]<'3' || argv[1][0]>'8' || argv[1][1]) return 2;
    s=argv[1][0]-'0';
    for (int i=1; i<MOD; ++i)
        for (int j=1; j<MOD; ++j)
            if (i*j%MOD==1) inverse[i]=j;
    count[0]=1;
    extend(0,0,1,0);
    fprintf(stderr,"s=%d prefixes=%llu rank checks=%llu circuits=%llu\n",
            s,prefixes,tested,hits);
    return ferror(stdout) ? 1 : 0;
}
