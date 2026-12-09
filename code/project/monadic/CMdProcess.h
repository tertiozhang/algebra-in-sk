//
// Created by 张逃逃 on 2018/6/8.
//

#ifndef MONADIC_CMDPROCESS_H
#define MONADIC_CMDPROCESS_H

#include <string>
#include <vector>
#include <queue>
#include <fstream>
#include "CMdCalculator.h"
#include "CMdTreeToString.h"

using namespace std;

class Process {
public:
    Process() {

    }

    ~Process() {

    }

    string to;
    unsigned_long index;
    int size;
    int id;

    friend bool operator<(const Process &a, const Process &b) {
        return a.size > b.size;
    }

};

/**
 * 生成sk字符串中间结果
 */
class CMdProcess {
private:
    static const int max_size;
    static const string file_path;
    Process **result_list;
    priority_queue<Process *> queue;

    int process_size;
    ofstream out;
    CMdCalculator *calculator;
    CMdTreeToString *treeToString;

    void add(Process *process1);

    void process(Process *process1);

    int contain(unsigned_long index);

    bool transform(point_type type, unsigned_long copyTree, unsigned_long tree, unsigned_long point);

    void write();

public:
    CMdProcess();

    ~CMdProcess();

    void start(unsigned_long index);

};


#endif //MONADIC_CMDPROCESS_H
