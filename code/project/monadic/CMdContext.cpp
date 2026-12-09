//
// Created by 张逃逃 on 2018/9/10.
//
#include <iostream>
#include "CMdContext.h"

using namespace std;

CMdContext::CMdContext() {

}

void CMdContext::insert(string key, unsigned_long value) {
    map1.insert(pair<string, unsigned_long>(key, value));
}

bool CMdContext::contain(string &key) {
    return map1.count(key) == 1;
}

unsigned_long CMdContext::getValue(string &key) {
    return map1[key];
}