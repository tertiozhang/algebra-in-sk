//
// Created by terti on 2018/3/20.
//


#ifndef MONADIC_CMDMEMORY_H
#define MONADIC_CMDMEMORY_H

#include <iostream>
#include "CMdNode.h"

class CMdMemory {
private:

public:
    static const int arr_length;
    CMdNode *nodeArr;
    unsigned_long *stk;
    unsigned_long stk_index;

    CMdMemory();

    ~CMdMemory();

    CMdNode *get(unsigned_long index);

    unsigned_long newNode();

    void freeTree(unsigned_long index);

    void freeNode(unsigned_long index);

    unsigned_long copyTree(unsigned_long index);
};

#endif //MONADIC_CMDMEMORY_H