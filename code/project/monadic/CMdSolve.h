//
// Created by 张逃逃 on 2018/9/4.
//

#ifndef MONADIC_CMDSOLVE_H
#define MONADIC_CMDSOLVE_H

#include <string>
#include <fstream>
#include "CMdGlobal.h"
#include "CMdEquList.h"
#include "CMdVarList.h"
#include "CMdTreeToString.h"
#include "CMdCalculator.h"

using namespace std;

class CMdSolve {
private:
    static int current_index;
    int current_equ;
    int equ_size;
    bool equ_result;
    CMdTreeToString *treeToString;
    CMdCalculator *calculator;
    vector<string> var_vector;
    vector<int> var_limit_vector;
    vector<string> free_var_vector;
    vector<CMdEqu *> equ_vector;
    ofstream out;

    unsigned_long getVarIndex();

    unsigned_long stringToTree(string &string1, CMdEqu *const equ);

    unsigned_long checkWord(string &word, CMdEqu *const equ);

    unsigned_long parseStr(string &string1, CMdEqu *const equ, int *index);

    void next();

    void last();

    void print();

    void exit();

    int findInVector(vector<string> &vector1, string &word);

public:
    CMdSolve(string file_out);

    ~CMdSolve();

    void solve();

    void addVar(string string1, string limit);

    void addEqu(string left, string right);

    void setDefine(string name_define, string sk_str_define);
};


#endif //MONADIC_CMDSOLVE_H
