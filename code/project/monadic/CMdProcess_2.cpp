//
// Created by 张逃逃 on 2018/9/16.
//

#include "CMdProcess_2.h"

const int CMdProcess_2::max_num = 30;

CMdProcess_2::CMdProcess_2() {
    calculator = new CMdCalculator();
}

CMdProcess_2::~CMdProcess_2() {
    delete calculator;
}

void CMdProcess_2::start(unsigned_long index, vector<unsigned_long> &vector1) {
    add(index, vector1);
    while (!queue.empty()) {
        MyProcess *p = queue.top();
        queue.pop();
        process(p, vector1);
        delete p;
    }
}

void CMdProcess_2::process(MyProcess *process1, vector<unsigned_long> &vector1) {
    vector<CMdPoint> point_vector;
    unsigned_long index = process1->index;
    calculator->getAllPoint(index, point_vector);
    int size = point_vector.size();
    for (int i = 0; i < size; i++) {
        unsigned_long copyTree = memory->copyTree(index);
        CMdPoint point = point_vector[i];
        transform(point.type, copyTree, index, point.index);
        if (contain(copyTree, vector1)) {
            memory->freeTree(copyTree);
        } else {
            add(copyTree, vector1);
        }
    }
    point_vector.clear();
}

bool CMdProcess_2::contain(unsigned_long index, vector<unsigned_long> &vector1) {
    int size = vector1.size();
    if (size >= max_num) {
        return true;
    } else {
        for (int i = 0; i < size; i++) {
            if (calculator->equalTree(index, vector1[i])) {
                return true;
            }
        }
        return false;
    }
}

bool CMdProcess_2::transform(point_type type, unsigned_long copyTree, unsigned_long tree, unsigned_long pointIndex) {
    if (pointIndex == tree) {
        if (type == CMdPoint::type_k) {
            calculator->kTransform(copyTree);
        } else if (type == CMdPoint::type_i) {
            calculator->iTransform(copyTree);
        } else {
            calculator->sTransform(copyTree);
        }
        return true;
    } else {
        CMdNode *copyNode = memory->get(copyTree);
        CMdNode *treeNode = memory->get(tree);
        if (treeNode->isTree()) {
            return transform(type, copyNode->getLeft(), treeNode->getLeft(), pointIndex) ||
                   transform(type, copyNode->getRight(), treeNode->getRight(), pointIndex);;
        } else {
            return false;
        }
    }
}

void CMdProcess_2::add(unsigned_long index, vector<unsigned_long> &vector1) {
    vector1.push_back(index);

    MyProcess *process1 = new MyProcess();
    process1->index = index;
    process1->length = calculator->getLength(index);
    queue.push(process1);
}