//
// Created by 张逃逃 on 2018/4/4.
//

#include "CMdNode.h"

const int CMdNode::EMPTY = 0;
const int CMdNode::S = 1;
const int CMdNode::K = 2;


CMdNode::CMdNode() : left(EMPTY), right(EMPTY) {

}
CMdNode::~CMdNode() {
    this->left = EMPTY;
    this->right = EMPTY;
}
unsigned_long CMdNode::getLeft() const {
    return this->left;
}

unsigned_long CMdNode::getRight() const {
    return this->right;
}

void CMdNode::setLeft(unsigned_long left) {
    this->left = left;
}

void CMdNode::setRight(unsigned_long right) {
    this->right = right;
}

void CMdNode::free() {
    this->left = EMPTY;
    this->right = EMPTY;
}

bool CMdNode::isSNode() {
    return this->left == EMPTY && this->right == S;
}

void CMdNode::build_S() {
    this->left = EMPTY;
    this->right = S;
}

bool CMdNode::isKNode() {
    return this->left == EMPTY && this->right == K;
}

void CMdNode::build_K() {
    this->left = EMPTY;
    this->right = K;
}

bool CMdNode::isLeafNode() {
    return this->left == EMPTY && this->right != EMPTY;
}

bool CMdNode::isTree() {
    return this->left != EMPTY && this->right != EMPTY;
}
//((((S S) K) ((S (K ((S S) (S ((S S) K))))) K)) g)
//x = s y = k z = ((S (K ((S S) (S ((S S) K))))) K)
//
//1:(((s ((S (K ((S S) (S ((S S) K))))) K)) (k ((S (K ((S S) (S ((S S) K))))) K))) g)
//x= ((S (K ((S S) (S ((S S) K))))) K) y = (k ((S (K ((S S) (S ((S S) K))))) K)) z = g
//2:((((S (K ((S S) (S ((S S) K))))) K) g) ((k ((S (K ((S S) (S ((S S) K))))) K)) g))
//4:((((S (K ((S S) (S ((S S) K))))) K) g) ((S (K ((S S) (S ((S S) K))))) K))
//x = (K ((S S) (S ((S S) K)))) y = k z = g
//5:((((K ((S S) (S ((S S) K)))) g) (k g)) ((S (K ((S S) (S ((S S) K))))) K))
//6:((((S S) (S ((S S) K))) (k g)) ((S (K ((S S) (S ((S S) K))))) K))
//x=s y = (S ((S S) K)) z = (k g)
//7:(((s (k g)) ((S ((S S) K)) (k g))) ((S (K ((S S) (S ((S S) K))))) K))
//x = (k g) y = ((S ((S S) K)) (k g)) z = ((S (K ((S S) (S ((S S) K))))) K)
//8:(((k g) ((S (K ((S S) (S ((S S) K))))) K)) (((S ((S S) K)) (k g)) ((S (K ((S S) (S ((S S) K))))) K)))
//9:(g (((S ((S S) K)) (k g)) ((S (K ((S S) (S ((S S) K))))) K)))
//x = ((S S) K) y = (k g) z = ((S (K ((S S) (S ((S S) K))))) K)
//10:(g ((((S S) K) ((S (K ((S S) (S ((S S) K))))) K)) ((k g) ((S (K ((S S) (S ((S S) K))))) K))))
//10:(g ((((S S) K) ((S (K ((S S) (S ((S S) K))))) K)) g))
//      ((((S S) K) ((S (K ((S S) (S ((S S) K))))) K)) g)

