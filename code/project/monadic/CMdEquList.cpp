//
// Created by 张逃逃 on 2018/9/14.
//
#include <iostream>
#include "CMdEquList.h"

using namespace std;

CMdEquList::CMdEquList() {
    process1 = new CMdProcess_2();
    calculator = new CMdCalculator();
    stringToTree = new CMdStringToTree();
    size = 0;
}

void CMdEquList::buildEqu(string left, string right) {
//    CMdEqu *equ = new CMdEqu(left, right);
//    vector1.push_back(equ);
//    size++;
}

bool CMdEquList::verify() {
    for (int i = 0; i < size; ++i) {
//        CMdEqu *equ = vector1[i];
//        bool b = equ->verify(stringToTree, calculator, process1);
//        if (!b) {
//            return false;
//        }
    }
    return true;
}
