//
// Created by 张逃逃 on 2018/8/8.
//

#ifndef MONADIC_CMDTREETOSTRING_H
#define MONADIC_CMDTREETOSTRING_H

#include <string>
#include "CMdNode.h"
#include "CMdGlobal.h"

using namespace std;

class CMdTreeToString {
private:
public:
    CMdTreeToString();

    ~CMdTreeToString();

    string toString(unsigned_long index);
};


#endif //MONADIC_CMDTREETOSTRING_H
