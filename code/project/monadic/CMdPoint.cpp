//
// Created by 张逃逃 on 2018/8/27.
//

#include "CMdPoint.h"

const point_type CMdPoint::type_none = 0;
const point_type CMdPoint::type_s = 1;
const point_type CMdPoint::type_k = 2;
const point_type CMdPoint::type_i = 3;

CMdPoint::CMdPoint(unsigned_long index, point_type type) {
    this->index = index;
    this->type = type;
}