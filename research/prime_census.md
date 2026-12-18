# Prime partners through ten million

[Audit](prime_census.py) · [Earlier intervals and completeness proof](prime_partners.md) · [C rejection filter](prime_screen.md) · [Four-state rule](prime_checksum.md)

For positive n let $R(n)$ contain the distinct prime factors of $n(n+1)$. For each prime $p\le10,000,000$ we ask which composite n have $R(n)=R(p)$. **There is no size limit on n.** There is no claim about arbitrary primes above the stated bound.

The previous census found 21 pairs through two million. The next 515,646 primes contribute exactly one new pair. Across all 664,579 primes this gives **18 primes with composite partners, 22 pairs and 21 distinct composites**. Both 2 and 3 pair with 8. The other prime supports cannot be shared by two odd primes because the largest element of an odd prime's support is that prime.

| New p | Composite n | Shared support |
|---:|---:|---|
| 4,188,161 | 8,573,165,567 | 2, 3, 11, 23, 31, 89, 4,188,161 |

This pair is predicted by the [earlier construction](prime_partners.md#a-useful-source-of-examples) with $t=2^{11}-1$, $p=t(t-1)-1$, $n=tp$. The complete search is what rules out other pairs in the interval. A separate [multiplier search](prime_reverse.md) has different limits and does not justify this continuous prime range.

## Two consequences for SK

The new pooled product has 12 additional factors of 2 and one additional factor of each of 3, 11 and 31. Thus only the question at 3 changes among the seven parity questions $2,3,5,7,17,257,65537$. The weighted sum on the four-state wheel changes by 26, giving a different position modulo four.

1. The **same seven questions** remain jointly sufficient and individually necessary for every prime cutoff from 65,537 through ten million. All earlier singleton witnesses still apply. The earlier table for lower cutoffs is unchanged. The **four-state minimum** also holds at ten million in the separate model with access to the support and a stream of factors with repetitions. The four-state lower bound already uses the class containing 5. The reference table must include the target prime supports through the new cutoff. Neither conclusion is a universal primality test.
2. On the 39 inputs in the 17 mixed support classes, the uniform SK parity reader takes 7,362 contractions. Choosing the questions after learning the support requires one question on each of 16 classes and three on the class of 5. These 17 compiled selectors occupy 248 leaves and take 1,369 contractions. The comparison excludes factoring, identifying the support, the census and compilation.

## Coverage

The interval endpoints below are inclusive. Each lower endpoint is one greater than the preceding upper endpoint, starting at 2,000,001.

| Upper endpoint | Number of primes | Mixed classes |
|---:|---:|---:|
| 2,520,000 | 35,490 | 0 |
| 2,960,000 | 29,682 | 0 |
| 3,330,000 | 24,805 | 0 |
| 3,360,000 | 1,943 | 0 |
| 4,880,000 | 99,791 | 1 |
| 6,000,000 | 72,205 | 0 |
| 6,900,000 | 57,434 | 0 |
| 7,730,000 | 52,514 | 0 |
| 8,510,000 | 48,962 | 0 |
| 9,040,000 | 33,160 | 0 |
| 9,540,000 | 31,153 | 0 |
| 10,000,000 | 28,507 | 0 |

The [second enumeration](prime_crosscheck.py) works with Pell families and a new-prime argument, using an optional [C exclusion test](prime_screen.c) that defers all undecided cases to integer arithmetic. The filtered search ran on all twelve intervals. A separate prime-counting implementation over the distinct floor quotients verified all counts and all 251 progress markers. The 27-prime overlap around the new pair is excluded from the interval totals. On that overlap each accelerated rejection was also checked by the unfiltered rule. Repeating all three intervals through 3,330,000 without C verified the same results on 89,977 primes and 43 progress markers. This cross-check uses the same underlying enumeration. The [first route](prime_partners.py) independently reconstructs the whole support class of the new pair and all 26 surrounding singleton classes in the overlap. Counting the correct number of inputs does not independently prove the correctness of every rejection.

We additionally selected the first prime above two million and every 64th prime thereafter in the extension. Both enumeration routes returned exactly the same complete classes for all 8,057 selections through 9,998,861. This fixed stride did not pick the extra mixed class, which was checked separately. This is a systematic sample, not a second complete enumeration by the first route.

## Reproduction

The default command rechecks the saved positive examples, cutoffs, programs and counts. It does not rerun the long negative search. For the earlier range see [the original commands](prime_partners.md#reproduction). For the extension run from the repository root with a fresh output directory.

```sh
python3 -B research/prime_census.py
mkdir -p build
cc -O3 -std=c11 -Wall -Wextra -Werror -fPIC -shared research/prime_screen.c -o build/libprime_screen.so
out=$(mktemp -d)
lo=2000001
for hi in 2520000 2960000 3330000 3360000 4880000 6000000 6900000 7730000 8510000 9040000 9540000 10000000
do
    python3 -B research/prime_screen.py --from-prime "$lo" --through "$hi" > "$out/screen$hi.log" || exit 1
    lo=$((hi+1))
done
python3 -B research/prime_census.py --logs "$out"
# Optional systematic comparison using eight workers
python3 -B research/prime_census.py --sample 8
```

The progress audit checks the reported primes at ranks 2,000, 4,000 and so forth in each interval, the completion record and the extra class. It rejects incomplete intervals. To run the unfiltered cross-check on the first three intervals, repeat the loop with just the first three endpoints, `prime_crosscheck.py` in place of `prime_screen.py`, filenames `check$hi.log` instead of `screen$hi.log` and `--reference` instead of `--logs`. Reset lo to 2,000,001 first.
