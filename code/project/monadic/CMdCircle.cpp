//
// Created by 张逃逃 on 2018/7/19.
//

#include "CMdCircle.h"

CMdCircle::CMdCircle() {
    calculator = new CMdCalculator();
}

CMdCircle::~CMdCircle() {
    delete calculator;
    calculator = NULL;
}

bool CMdCircle::hasCircle(unsigned_long index) {
    unsigned_long copyTree = memory->copyTree(index);
    for (int i = 0; i < 20; i++) {
        CMdPoint point = calculator->getPoint(copyTree);
        if (point.type == CMdPoint::type_none) {
            memory->freeTree(copyTree);
            return false;
        } else {
            transform(point);
            if (calculator->equalTree(index, copyTree)) {
                memory->freeTree(copyTree);
                return true;
            }
        }
    }
    memory->freeTree(copyTree);
    return false;
}

void CMdCircle::transform(CMdPoint point) {
    point_type type = point.type;
    unsigned_long index = point.index;
    if (type == CMdPoint::type_k) {
        calculator->kTransform(index);
    } else if (type == CMdPoint::type_i) {
        calculator->iTransform(index);
    } else if (type == CMdPoint::type_s) {
        calculator->sTransform(index);
    }
}
