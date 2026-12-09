//
// Created by 张逃逃 on 2018/9/14.
//

#ifndef MONADIC_CMDEQULIST_H
#define MONADIC_CMDEQULIST_H

#include <vector>
#include "CMdEqu.h"
#include "CMdStringToTree.h"
#include "CMdProcess_2.h"
#include "CMdGlobal.h"
#include "CMdTreeToString.h"
using namespace std;

class CMdEquList {
private:
    vector<CMdEqu *> vector1;
    CMdCalculator *calculator;
    CMdProcess_2 *process1;
    CMdStringToTree *stringToTree;
    int size;
public:
    CMdEquList();

    void buildEqu(string left, string right);

    bool verify();
};

#endif //MONADIC_CMDEQULIST_H
