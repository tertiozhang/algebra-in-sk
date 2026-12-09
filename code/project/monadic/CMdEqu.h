//
// Created by 张逃逃 on 2018/9/14.
//

#ifndef MONADIC_CMDEQU_H
#define MONADIC_CMDEQU_H

#include <string>
#include "CMdCalculator.h"
#include "CMdProcess_2.h"
#include "CMdVarList.h"

using namespace std;

class CMdEqu {
private:
    void free(vector<unsigned_long> &vector1);

    CMdCalculator *calculator;
    CMdProcess_2 *process1;
    CMdVarList *varList;
    unsigned_long left;
    unsigned_long right;
    int free_var;
public:

    CMdEqu();

    ~CMdEqu();

    void setLeft(unsigned_long left);

    void setRight(unsigned_long right);

    bool find();

    void addFreeVar(unsigned_long index, int sk_limit);

    bool verify();

    bool hasFreeVar();
};


#endif //MONADIC_CMDEQU_H
