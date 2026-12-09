//
// Created by 张逃逃 on 2018/9/6.
//
#include <iostream>
#include "CMdVarList.h"

using namespace std;

CMdVarList::CMdVarList() {
    calculator = new CMdCalculator();
    size = 0;
}

CMdVarList::~CMdVarList() {
    delete calculator;
    for (int i = 0; i < size; ++i) {
        CMdProduceSK *produceSK = producesk_vector[i];
        delete produceSK;
    }
    producesk_vector.clear();
    vector1.clear();
    size = 0;
}

void CMdVarList::addVarIndex(unsigned_long index, int sk_limit) {
    vector1.push_back(index);
    producesk_vector.push_back(new CMdProduceSK(sk_limit));
    size++;
}

bool CMdVarList::step() {
    for (int i = 0; i < size; i++) {
        unsigned_long index = vector1[i];
        CMdProduceSK *produceSK = producesk_vector[i];
        bool b = stepOne(index, produceSK);
        if (b) {
            return true;
        }
    }
    return false;

}

bool CMdVarList::stepOne(unsigned_long index, CMdProduceSK *produceSK) {
    while (produceSK->carry(index)) {
        CMdPoint point = calculator->getPoint(index);
        if (point.type == CMdPoint::type_none) {
            return true;
        }
    }
    return false;
}



