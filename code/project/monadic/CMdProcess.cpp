//
// Created by 张逃逃 on 2018/6/8.
//

#include "CMdProcess.h"

const int CMdProcess::max_size = 10;
const string CMdProcess::file_path = "./test.md";

CMdProcess::CMdProcess() {
    process_size = 0;
    calculator = new CMdCalculator();
    treeToString = new CMdTreeToString();
    out.open(file_path, ios::out);
    result_list = new Process *[max_size]();
}

CMdProcess::~CMdProcess() {
    out.close();
}

void CMdProcess::start(unsigned_long index) {
    process_size = 0;
    Process *process1 = new Process();
    process1->index = index;
    process1->size = calculator->getLength(index);
    process1->id = process_size;
    add(process1);
    while (!queue.empty()) {
        Process *p = queue.top();
        queue.pop();
        process(p);
    }
    write();
}

void CMdProcess::write() {
    if (process_size < max_size) {
        out << "no swell" << endl;
    }
    for (int i = 0; i < process_size; i++) {
        Process *process1 = result_list[i];
        out << "id:" << to_string(process1->id) << endl;
        out << "to:" << process1->to << endl;
        out << "exp:" << treeToString->toString(process1->index) << endl;
        memory->freeTree(process1->index);
        delete process1;
        process1 = NULL;
    }
//    vector<Process *>().swap(result_vector);
//    result_vector.clear();
    out << "=========" << endl;
}

void CMdProcess::process(Process *process1) {
    vector<CMdPoint> vector1;
    unsigned_long index = process1->index;
    calculator->getAllPoint(index, vector1);
    int size = vector1.size();
    for (int i = 0; i < size; i++) {
        unsigned_long copyTree = memory->copyTree(index);
        CMdPoint point = vector1[i];
        transform(point.type, copyTree, index, point.index);
        int contain_id = contain(copyTree);
        if (contain_id == -1) {
            string s;
            if (point.type == CMdPoint::type_k) {
                s += "k";
            } else if (point.type == CMdPoint::type_i) {
                s += "i";
            } else {
                s += "s";
            }
            if (process_size >= max_size) {
                s += "?";
            } else {
                s += to_string(process_size);
            }
            process1->to += s;
            process1->to += ",";
            Process *p = new Process();
            p->index = copyTree;
            p->size = calculator->getLength(copyTree);
            p->id = process_size;
            add(p);
        } else {
            string s;
            if (point.type == CMdPoint::type_k) {
                s += "k";
            } else if (point.type == CMdPoint::type_i) {
                s += "i";
            } else {
                s += "s";
            }
            s += to_string(contain_id);
            process1->to += s;
            process1->to += ",";
            memory->freeTree(copyTree);
        }
    }
    vector1.clear();
}

bool CMdProcess::transform(point_type type, unsigned_long copyTree, unsigned_long tree, unsigned_long point) {
    if (point == tree) {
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
            return transform(type, copyNode->getLeft(), treeNode->getLeft(), point) ||
                   transform(type, copyNode->getRight(), treeNode->getRight(), point);;
        } else {
            return false;
        }
    }
}

int CMdProcess::contain(unsigned_long index) {
    if (process_size >= max_size) {
        return -1;
    } else {
        for (int i = 0; i < process_size; i++) {
            Process *process1 = result_list[i];
            if (calculator->equalTree(index, process1->index)) {
                return process1->id;
            }
        }
        return -1;
    }
}

void CMdProcess::add(Process *process1) {
    if (process_size < max_size) {
        result_list[process_size] = process1;
        queue.push(process1);
        process_size++;
    }
}