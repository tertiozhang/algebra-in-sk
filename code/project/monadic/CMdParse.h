//
// Created by 张逃逃 on 2018/4/25.
//

#ifndef MONADIC_CMDPARSE_H
#define MONADIC_CMDPARSE_H

#include "CMdContext.h"
#include "CMdGlobal.h"
#include "CMdSolve.h"

using namespace std;

class CMdParse {
private:
    static const char SPACE;
    static const char LEFT_BRACKET;
    static const char RIGHT_BRACKET;
    static const string DEFINE;
    static const string VAR;
    static const string EVAL;
    string file_in;
    CMdSolve *mdSolve;

    void parseEqu(string line);

    void parseDefine(string line);

public:
    void parseFile();

    void solve();

    CMdParse(string file_in);

    ~CMdParse();
};


#endif //MONADIC_CMDPARSE_H
