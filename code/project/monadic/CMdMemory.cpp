//
// Created by terti on 2018/3/20.
//


#include "CMdMemory.h"

using namespace std;
const int CMdMemory::arr_length = 15000000;

CMdMemory::CMdMemory() {
    stk_index = 0;
    nodeArr = new CMdNode[arr_length]();
    stk = new unsigned_long[arr_length];
    for (unsigned_long i = 1; i < arr_length; i++) {
        stk[stk_index] = i;
        stk_index++;
    }
}

CMdMemory::~CMdMemory() {
    stk_index = 0;
    delete[]stk;
    delete[]nodeArr;
}

unsigned_long CMdMemory::newNode() {
    stk_index--;
    unsigned_long index = stk[stk_index];
    stk[stk_index] = 0;
    if (index == 0) {
        throw std::invalid_argument("CMdMemory::index incorrect");
    }
    return index;
}

CMdNode *CMdMemory::get(unsigned_long index) {
    return nodeArr + index;
}

void CMdMemory::freeTree(unsigned_long index) {
    CMdNode *node = get(index);
    if (node->isTree()) {
        freeTree(node->getLeft());
        freeTree(node->getRight());
    }
    node->free();
    stk[stk_index] = index;
    stk_index++;
}

void CMdMemory::freeNode(unsigned_long index) {
    CMdNode *node = get(index);
    node->free();
    stk[stk_index] = index;
    stk_index++;
}

unsigned_long CMdMemory::copyTree(unsigned_long index) {
    unsigned_long copyIndex = newNode();
    CMdNode *copyNode = get(copyIndex);
    CMdNode *rootNode = get(index);
    if (rootNode->isTree()) {
        unsigned_long leftIndex = rootNode->getLeft();
        unsigned_long rightIndex = rootNode->getRight();
        copyNode->setLeft(copyTree(leftIndex));
        copyNode->setRight(copyTree(rightIndex));
    } else {
        copyNode->setLeft(rootNode->getLeft());
        copyNode->setRight(rootNode->getRight());
    }
    return copyIndex;
}
