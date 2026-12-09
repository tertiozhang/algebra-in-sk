//
// Created by 张逃逃 on 2018/5/30.
//

#ifndef MONADIC_CMDSOLVE_H
#define MONADIC_CMDSOLVE_H

#include <fstream>
#include "CMdTimeCounter.h"

typedef unsigned char my_int;
typedef unsigned char MY_BOOL;
static const MY_BOOL TRUE = 1;
static const MY_BOOL FALSE = 0;
using namespace std;

class StringHelper {
public:


    char *str;//字符串
    my_int index;//? 出现的位置
    my_int length;//字符串的长度
    my_int effective_length;//有效长度 只计算 s k ?
    MY_BOOL isSTree;//(((? ?) ?) ?) 此结构不生成(((s k) ?) ?)字符串 isSTree=TURE isKTree一定为TRUE
    MY_BOOL isKTree;//((? ?) ?) 此结构不生成 ((k ?) ?)

    StringHelper(char *s,
                 my_int i,
                 my_int l,
                 my_int e_l,
                 MY_BOOL isST,
                 MY_BOOL isKT) : str(s),
                                 index(i),
                                 length(l),
                                 effective_length(e_l),
                                 isSTree(isST),
                                 isKTree(isKT) {

    }

    ~StringHelper() {
        delete[] str;
        index = 0;
        length = 0;
        effective_length = 0;
        isSTree = FALSE;
        isKTree = FALSE;
    }
};


class Node {
public:
    StringHelper *value;
    Node *next;

    Node(StringHelper *v, Node *n) : value(v), next(n) {}
};

class CMdSourceBuilder {
private:
    static const char S_CHAR = 's';
    static const char K_CHAR = 'k';
    static const char SPACE_CHAR = ' ';
    static const char LEFT_PARENTHESIS_CHAR = '(';
    static const char RIGHT_PARENTHESIS_CHAR = ')';
    static const char QUESTION_MARK_CHAR = '?';
    Node *list;
    Node *lastNode;
    unsigned long long num;
    ofstream outfile;
    ofstream outfile_sk;
    ofstream outfile_abandon;

    void solve(StringHelper *sHelper);

    void buildQuestionMarkStr(char *str, my_int index);

    void solve_1(StringHelper *sHelper);

    void abandonS_and_K(StringHelper *sHelper);

    void abandonK(StringHelper *sHelper);

    void buildAll(StringHelper *sHelper);

public:
    uint64_t time_new;
    uint64_t time_for;
    static const int LENGTH = 5;

    unsigned long long build();

    void newString(char **str, int length);

    CMdSourceBuilder();

    ~CMdSourceBuilder();
};


#endif //MONADIC_CMDSOLVE_H
