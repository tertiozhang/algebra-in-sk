//
// Created by 张逃逃 on 2018/8/8.
//

#include "CMdTreeToString.h"

CMdTreeToString::CMdTreeToString() {
}

CMdTreeToString::~CMdTreeToString() {
}

string CMdTreeToString::toString(unsigned_long index) {
    string string1;
    CMdNode *node = memory->get(index);
    if (node->isLeafNode()) {
        if (node->isSNode()) {
            string1.append("s");
        } else if (node->isKNode()) {
            string1.append("k");
        } else {
            unsigned_long right = node->getRight();
            string1.append(to_string(right));
        }
    } else if (node->isTree()) {
        unsigned_long leftIndex = node->getLeft();
        unsigned_long rightIndex = node->getRight();
        string1.append("(");
        string leftStr = toString(leftIndex);
        string1.append(leftStr);
        string1.append(" ");
        string rightStr = toString(rightIndex);
        string1.append(rightStr);
        string1.append(")");
    }
    return string1;
}