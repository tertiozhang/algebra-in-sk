//
// Created by 张逃逃 on 2018/9/6.
//

#ifndef MONADIC_CMDVARLIST_H
#define MONADIC_CMDVARLIST_H


#include <vector>
#include "CMdProduceSK.h"
#include "CMdCalculator.h"
#include "CMdNode.h"
#include "CMdTreeToString.h"

using namespace std;

class CMdVarList {
private:
    vector<CMdProduceSK *> producesk_vector;
    CMdCalculator *calculator;
    int size;
    vector<unsigned_long> vector1;

    bool stepOne(unsigned_long index, CMdProduceSK *produceSK);

public:

    CMdVarList();

    ~CMdVarList();

    void addVarIndex(unsigned_long index, int sk_limit);

    bool step();
};


#endif //MONADIC_CMDVARLIST_H
