//
// Created by 张逃逃 on 2018/7/6.
//


#include "CMdProduceSK.h"

CMdProduceSK::CMdProduceSK(int limit) {
    my_limit = limit;
}

CMdProduceSK::~CMdProduceSK() {
    my_limit = 0;
}

bool CMdProduceSK::carry(unsigned_long index) {
    CMdNode *rootNode = memory->get(index);
    if (rootNode->isSNode()) {
        return s_carry(rootNode);
    } else if (rootNode->isKNode()) {
        if (my_limit <= 0) {
            return false;
        } else {
            return k_carry(rootNode);
        }
    } else {
        unsigned_long leftIndex = rootNode->getLeft();
        bool left_bool = carry(leftIndex);
        if (!left_bool) {//左边没有进位成功
            resetTree(memory->get(leftIndex));//左边变为s
            unsigned_long rightIndex = rootNode->getRight();
            bool right_bool = carry(rightIndex);
            if (!right_bool) {//右边没有进位成功
                resetTree(rootNode);//根节点变为s
                my_limit++;//limit 加一
                return false;
            } else {
                return true;
            }
        } else {
            return true;
        }
    }
}

bool CMdProduceSK::s_carry(CMdNode *rootNode) {
    rootNode->build_K();
    return true;
}

bool CMdProduceSK::k_carry(CMdNode *rootNode) {
    unsigned_long leftIndex = memory->newNode();
    unsigned_long rightIndex = memory->newNode();
    CMdNode *leftNode = memory->get(leftIndex);
    CMdNode *rightNode = memory->get(rightIndex);
    leftNode->build_S();
    rightNode->build_S();
    rootNode->setLeft(leftIndex);
    rootNode->setRight(rightIndex);
    my_limit--;
    return true;
}

void CMdProduceSK::resetTree(CMdNode *rootNode) {
    if (rootNode->isTree()) {
        memory->freeTree(rootNode->getLeft());
        memory->freeTree(rootNode->getRight());
    }
    rootNode->build_S();
}
