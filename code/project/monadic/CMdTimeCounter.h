//
// Created by 张逃逃 on 2018/7/10.
//

#ifndef MONADIC_CMDTIMECOUNTER_H
#define MONADIC_CMDTIMECOUNTER_H

#include <cstdint>
/**
 * 时间戳计时器
 */
class CMdTimeCounter {
public:
    static uint64_t perf_counter();
};


#endif //MONADIC_CMDTIMECOUNTER_H
