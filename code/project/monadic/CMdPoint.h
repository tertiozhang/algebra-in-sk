//
// Created by 张逃逃 on 2018/8/27.
//

#ifndef MONADIC_CMDPOINT_H
#define MONADIC_CMDPOINT_H

#include "CMdNode.h"

typedef int point_type;

/**
 * 算点的数据结构
 */
class CMdPoint {
public:
    static const point_type type_none;
    static const point_type type_s;
    static const point_type type_k;
    static const point_type type_i;
    unsigned_long index;
    point_type type;

    CMdPoint(unsigned_long index, point_type type);
};


#endif //MONADIC_CMDPOINT_H
