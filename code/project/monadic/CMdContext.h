//
// Created by 张逃逃 on 2018/9/10.
//

#ifndef MONADIC_CMDMAP_H
#define MONADIC_CMDMAP_H

#include <string>
#include <map>
#include "CMdNode.h"

using namespace std;

class CMdContext {
private:

public:
    map<string, unsigned_long> map1;

    CMdContext();

    void insert(string key, unsigned_long value);

    bool contain(string &key);

    unsigned_long getValue(string &key);
};


#endif //MONADIC_CMDMAP_H
