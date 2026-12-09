//
// Created by 张逃逃 on 2018/9/14.
//

#include "CMdEqu.h"

CMdEqu::CMdEqu() {
    free_var = 0;
    varList = NULL;
    calculator = new CMdCalculator();
    process1 = new CMdProcess_2();
}

CMdEqu::~CMdEqu() {
    free_var = 0;
    delete calculator;
    delete process1;
    if (varList != NULL) {
        delete varList;
    }
}

void CMdEqu::setLeft(unsigned_long left) {
    this->left = left;
}

void CMdEqu::setRight(unsigned_long right) {
    this->right = right;
}

void CMdEqu::free(vector<unsigned_long> &vector1) {
    int size = vector1.size();
    for (int i = 0; i < size; i++) {
        memory->freeTree(vector1[i]);
    }
}

bool CMdEqu::hasFreeVar() {
    return free_var > 0;
}

void CMdEqu::addFreeVar(unsigned_long index, int sk_limit) {
    free_var++;
    if (varList == NULL) {
        varList = new CMdVarList();
    }
    varList->addVarIndex(index, sk_limit);
}

bool CMdEqu::find() {
    while (varList->step()) {
        bool v = verify();
        if (v) {
            return true;
        }
    }
    return false;
}

bool CMdEqu::verify() {
    unsigned_long leftTree = memory->copyTree(left);
    vector<unsigned_long> left_vector;
    process1->start(leftTree, left_vector);

    int leftSize = left_vector.size();
    for (int i = 0; i < leftSize; ++i) {
        unsigned_long leftIndex = left_vector[i];
        if (calculator->equalTree(leftIndex, right)) {
            free(left_vector);
            return true;
        }
    }
    free(left_vector);
    return false;
}

