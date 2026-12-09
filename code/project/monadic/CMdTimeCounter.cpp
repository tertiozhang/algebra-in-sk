//
// Created by 张逃逃 on 2018/7/10.
//


#include "CMdTimeCounter.h"
uint64_t CMdTimeCounter::perf_counter() {
    uint32_t lo, hi;
    // take time stamp counter, rdtscp does serialize by itself, and is much cheaper than using CPUID
    __asm__ __volatile__ ("rdtscp" : "=a"(lo), "=d"(hi));
    return ((uint64_t) lo) | (((uint64_t) hi) << 32);
}
