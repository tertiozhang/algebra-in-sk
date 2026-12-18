/* Optional exact negative filter for prime_crosscheck.start. Never accepts.
 * The caller supplies squarefree d, floor(sqrt(d)), the support radical R
 * and a multiple M of R with no other prime factors. Use 0 for "defer". */
#include <stdint.h>

static uint64_t gcd64(uint64_t a, uint64_t b) {
    while (b) {
        uint64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

int outside(uint64_t d, uint64_t root, uint64_t R, uint64_t M) {
    if (!root || root >= (1ULL << 31) || root*root >= d ||
        (root+1)*(root+1) <= d || R < 2 || !M || M % R || R % d)
        return 0;
    uint64_t a = root, u = 0, v = 1, prev = 1, cur = 0;
    int large = 0;
    do {
        /* Continued-fraction denominators. They never decrease after 1. */
        __uint128_t next = (__uint128_t)a * cur + prev;
        prev = cur;
        if (next >= M) {
            large = 1;
            next %= M;
        }
        cur = (uint64_t)next;
        u = a*v - u;
        v = (d-u*u)/v;
        a = (root+u)/v;
    } while (v != 1);

    if (large)
        return gcd64(M/gcd64(M, cur), R) == R;
    while (cur > 1) {
        uint64_t g = gcd64(cur, R);
        if (g == 1) return 1;
        cur /= g;
    }
    return 0;
}
