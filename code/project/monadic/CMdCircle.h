//
// Created by 张逃逃 on 2018/7/19.
//

#ifndef MONADIC_CMDCIRCLE_H
#define MONADIC_CMDCIRCLE_H

#include "CMdGlobal.h"
#include "CMdCalculator.h"

class CMdCircle {
private:
    CMdCalculator *calculator;

    void transform(CMdPoint point);

public:

    bool hasCircle(unsigned_long index);

    CMdCircle();

    ~CMdCircle();
};


#endif //MONADIC_CMDCIRCLE_H
