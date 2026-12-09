//
// Created by 张逃逃 on 2018/9/16.
//

#ifndef MONADIC_CMDPROCESS_2_H
#define MONADIC_CMDPROCESS_2_H

#include <queue>
#include <vector>
#include "CMdNode.h"
#include "CMdCalculator.h"
#include "CMdTreeToString.h"
using namespace std;

class MyProcess {
public:
    MyProcess() {

    }

    ~MyProcess() {

    }

    unsigned_long index;
    int length;

    friend bool operator<(const MyProcess &a, const MyProcess &b) {
        return a.length > b.length;
    }

};

class CMdProcess_2 {
private:
    static const int max_num;

    priority_queue<MyProcess *> queue;
    CMdCalculator *calculator;

    void add(unsigned_long index, vector<unsigned_long> &vector1);

    void process(MyProcess *process1, vector<unsigned_long> &vector1);

    bool transform(point_type type, unsigned_long copyTree, unsigned_long tree, unsigned_long pointIndex);

    bool contain(unsigned_long index, vector<unsigned_long> &vector1);

public:
    CMdProcess_2();

    ~CMdProcess_2();

    void start(unsigned_long index, vector<unsigned_long> &vector1);
};


#endif //MONADIC_CMDPROCESS_2_H
