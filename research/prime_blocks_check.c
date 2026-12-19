/* Independent odd-only segmented sieve. One window per final prime.
   cc -O3 -std=c11 research/prime_blocks_check.c -o /tmp/check_prime_blocks
   /tmp/check_prime_blocks 10000000000 */
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { WIDTH = 262144, CAP = 262144, ROOT = 100000 };
static unsigned char composite[WIDTH], small[ROOT+1];
static uint64_t queue[CAP], histogram[CAP];
static uint64_t limit, total, endpoint, sum, primes, peak, first, len;
static int64_t difference;

static void accept(uint64_t p) {
    if (len+1 >= CAP) abort();
    queue[(first+len)%CAP] = p;
    sum += p;
    ++len;
    ++primes;
    while (sum > limit) {
        sum -= queue[first];
        first = (first+1)%CAP;
        --len;
    }
    if (len > peak) peak = len;
    ++histogram[len];
    total += len;
    /* All suffixes except a prefix starting at 2 have the parity of
       their length. Count odd sums minus even sums. */
    difference += (int64_t)(len%2);
    if (len == primes) difference += (len%2) ? -2 : 2;
    if (sum == limit) {
        ++endpoint;
        fprintf(stderr, "hit: %" PRIu64 " through %" PRIu64 ", length %" PRIu64 "\n",
                queue[first], p, len);
    }
}

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    char *end;
    limit = strtoull(argv[1], &end, 10);
    if (*end || !limit || limit > UINT64_C(10000000000)) return 2;
    for (uint64_t p=2; p*p<=ROOT; ++p)
        if (!small[p])
            for (uint64_t j=p*p; j<=ROOT; j+=p) small[j]=1;
    if (limit >= 2) accept(2);
    for (uint64_t lo=3; lo<=limit; lo+=2*WIDTH) {
        uint64_t hi=lo+2*(WIDTH-1);
        if (hi > limit) hi=limit;
        memset(composite,0,sizeof composite);
        for (uint64_t p=3; p*p<=hi; p+=2) {
            if (small[p]) continue;
            uint64_t j=((lo+p-1)/p)*p;
            if (j<p*p) j=p*p;
            if (j%2==0) j+=p;
            for (; j<=hi; j+=2*p) composite[(j-lo)/2]=1;
        }
        for (uint64_t i=0; lo+2*i<=hi; ++i)
            if (!composite[i]) accept(lo+2*i);
    }
    fprintf(stderr, "primes=%" PRIu64 " blocks=%" PRIu64 " bias=%" PRId64
            " endpoint=%" PRIu64 " longest=%" PRIu64 "\n",
            primes, total, difference, endpoint, peak);
    for (uint64_t r=peak; r; --r) histogram[r-1]+=histogram[r];
    for (uint64_t r=1; r<=peak; ++r) printf("%" PRIu64 "\n",histogram[r]);
    return 0;
}
