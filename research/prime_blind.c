/* Optional GMP accelerator for the base-3 criterion in prime_blind.md.
   Read one exponent and sign per row, return that row and the test bit. */
#include <gmp.h>
#include <stdio.h>

int main(void) {
    unsigned j;
    int sign, count;
    mpz_t k, p, e, x, y;
    mpz_inits(k, p, e, x, y, NULL);
    mpz_set_ui(x, 3);
    while ((count = scanf("%u%d", &j, &sign)) == 2) {
        if (j < 2 || j > 1000000 || (sign != -1 && sign != 1))
            return 2;
        mpz_set_ui(k, 1);
        mpz_mul_2exp(k, k, j);
        mpz_set_si(p, 3 * sign);
        mpz_add(p, p, k);
        mpz_mul(p, p, k);
        mpz_add_ui(p, p, 1);
        mpz_sub_ui(e, p, 1);
        mpz_divexact_ui(e, e, 2);
        mpz_powm(y, x, e, p);
        mpz_add_ui(y, y, 1);
        printf("%u %d %d\n", j, sign, mpz_cmp(y, p) == 0);
        fflush(stdout);
    }
    mpz_clears(k, p, e, x, y, NULL);
    return count != EOF || ferror(stdin) || ferror(stdout);
}
