/* Enumerate support matches (p,p+1) vs (kp,kp+s), k < p.
 * Here p is a candidate. The caller still has to check primality.
 * Build with Clang or GCC, including their 128-bit integer extension. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <inttypes.h>

#define LIMIT 50000000
#define SLOTS 128
static uint32_t *smallest;
static uint32_t k, h, primes[16], count;
static int sign;
static uint64_t cap, radical, modulus, partials, congruent;
static uint64_t power[64], key[64];
static unsigned next[64], bucket[SLOTS];

static uint64_t gcd64(uint64_t a, uint64_t b) {
    while (b) {
        uint64_t r = a % b;
        a = b;
        b = r;
    }
    return a;
}

/* Return the inverse of q modulo k rad(k). q divides k-sign. */
static uint64_t inverse(uint64_t q) {
    uint64_t a = modulus, b = q;
    __int128 x = 0, y = 1;
    while (b) {
        uint64_t r = a % b;
        __int128 v = x - (a/b)*y;
        a = b; b = r;
        x = y; y = v;
    }
    if (a != 1) abort();
    return (uint64_t)(x < 0 ? x + modulus : x);
}

static unsigned slot(uint64_t x) {
    return (unsigned)((x ^ (x >> 13) ^ (x >> 27)) % SLOTS);
}

static void emit(uint64_t m, uint64_t support) {
    if (m < (uint64_t)k*(k+1)+sign) return;
    ++congruent;
    uint64_t v = (m+h)/k;   /* p+1 */
    if (v % support) return;
    uint64_t z = v;
    while (z > 1) {
        uint64_t g = gcd64(z, radical*support);
        if (g == 1) return;
        z /= g;
    }
    printf("%u %d %" PRIu64 " %" PRIu64 "\n", k, sign, v-1, m);
    fflush(stdout);
}

/* v has no factor primes[0]. Its residue determines which powers to try. */
static void visit(unsigned start, uint64_t v, uint64_t support) {
    ++partials;
    uint64_t r = v % modulus;
    for (unsigned j = bucket[slot(r)]; j; j = next[j]) {
        if (key[j] == r && v <= cap/power[j])
            emit(v * power[j], support * (j == 1 ? 1 : primes[0]));
    }
    for (unsigned i = start; i < count; ++i) {
        unsigned q = primes[i];
        if (v <= cap/q) visit(i, v*q, support * (support % q ? q : 1));
    }
}

static void branch(void) {
    h = k - sign;
    if (h == 1) return;
    count = 0;
    for (uint32_t n = h; n > 1;) {
        unsigned q = smallest[n] ? smallest[n] : n;
        primes[count++] = q;
        do n /= q; while (n % q == 0);
    }
    for (unsigned i=0; i<SLOTS; ++i) bucket[i] = 0;
    uint64_t inv = inverse(primes[0]);
    uint64_t r = modulus - h;  /* k rad(k) > h */
    uint64_t x = 1;
    for (unsigned j = 1; ; ++j) {
        unsigned b = slot(r);
        key[j] = r;
        power[j] = x;
        next[j] = bucket[b];
        bucket[b] = j;
        if (x > cap/primes[0]) break;
        x *= primes[0];
        r = (__uint128_t)r * inv % modulus;
    }
    visit(1, 1, 1);
}

int main(int argc, char **argv) {
    if (argc != 4) return 1;
    uint64_t lo = strtoull(argv[1], NULL, 10), hi = strtoull(argv[2], NULL, 10);
    cap = strtoull(argv[3], NULL, 10);
    if (lo < 2 || hi > LIMIT || lo > hi || !cap || cap > (1ULL << 62)) return 1;
    smallest = calloc(hi+2, sizeof *smallest);
    if (!smallest) return 1;
    for (unsigned i=2; i*i<=hi+1; ++i)
        if (!smallest[i])
            for (unsigned j=i*i; j<=hi+1; j+=i)
                if (!smallest[j]) smallest[j] = i;
    for (k=lo; k<=hi; ++k) {
        radical = 1;
        for (uint32_t n=k; n>1;) {
            unsigned q = smallest[n] ? smallest[n] : n;
            radical *= q;
            do n /= q; while (n % q == 0);
        }
        modulus = k*radical;
        for (sign=-1; sign<=1; sign+=2) branch();
        if (k % 1000000 == 0) fprintf(stderr, "through %u\n", k);
    }
    fprintf(stderr, "complete %" PRIu64 "..%" PRIu64 " partials %" PRIu64
            " congruent %" PRIu64 "\n", lo, hi, partials, congruent);
    free(smallest);
    return 0;
}
