//
// Created by 张逃逃 on 2018/7/10.
//

#ifndef MONADIC_CMDSTRINGTOTREE_H
#define MONADIC_CMDSTRINGTOTREE_H

#include <string>
#include <stack>
#include "CMdGlobal.h"

using namespace std;

/**
 * 字符串生成一颗二进制树
 */
class CMdStringToTree {
private:
    static const char RIGHT_BRACKET;
    static int current_index;

    void checkWord(string &word, stack<unsigned_long> &stk);

public:
    CMdStringToTree();

    unsigned_long stringToTree(string &string1);

};


#endif //MONADIC_CMDSTRINGTOTREE_H
