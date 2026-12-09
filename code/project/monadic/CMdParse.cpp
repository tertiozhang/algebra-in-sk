//
// Created by 张逃逃 on 2018/4/25.
//
#include <iostream>
#include <algorithm>
#include <fstream>
#include "CMdParse.h"

const char CMdParse::SPACE = ' ';
const char CMdParse::LEFT_BRACKET = '(';
const char CMdParse::RIGHT_BRACKET = ')';
const string CMdParse::DEFINE = "define";
const string CMdParse::VAR = "var";
const string CMdParse::EVAL = "eval";

CMdParse::CMdParse(string file_in) {
    this->file_in = file_in;
    mdSolve = new CMdSolve(file_in);
}

CMdParse::~CMdParse() {
    delete mdSolve;
}

void CMdParse::parseFile() {
    ifstream in(file_in, ios::in);
    string line;
    if (!in.is_open()) {
        cout << "Error opening file" << endl;
        exit(1);
    }
    while (!in.eof()) {
        getline(in, line);
        if (in.fail()) {
            break;
        }
        string tem = line;
        transform(tem.begin(), tem.end(), tem.begin(), ::tolower); //转换为小写
        string::size_type position;
        position = tem.find(VAR);
        if (position != string::npos) {
            //解析var
            int size = line.size();
            int p = line.rfind(" ");
            string var_name = line.substr(VAR.size() + 2, p - (VAR.size() + 2));
            string var_limit = line.substr(p + 1, size - p - 2);
            mdSolve->addVar(var_name, var_limit);
        } else {
            position = tem.find(EVAL);
            if (position != string::npos) {
                //解析equ
                parseEqu(line);
            } else {
                position = tem.find(DEFINE);
                if (position != string::npos) {
                    parseDefine(line);
                } else {

                }
            }

        }
        tem.clear();
    }
}

void CMdParse::parseDefine(string line) {
    string name_define;
    int size = line.size();
    for (int i = DEFINE.size() + 2; i < size; i++) {
        char ch = line[i];
        if (ch == SPACE) {
            string sk_str_define = line.substr(i + 1, size - i - 2);
            mdSolve->setDefine(name_define, sk_str_define);
            break;
        } else if ((ch >= 'a' && ch <= 'z') || (ch >= 'A' && ch <= 'Z')) {
            name_define += ch;
        } else {

        }
    }
}

void CMdParse::parseEqu(string line) {
    int left_bracket_num = 0;
    string left;
    string right;
    int size = line.size();
    for (int i = EVAL.size() + 2; i < size; ++i) {
        char c = line[i];
        if (c == SPACE) {
            if (left_bracket_num == 0) {
                right = line.substr(i + 1, size - i - 2);
                mdSolve->addEqu(left, right);
                break;
            } else {
                left += c;
            }
        } else if (c == LEFT_BRACKET) {
            left_bracket_num++;
            left += c;
        } else if (c == RIGHT_BRACKET) {
            left_bracket_num--;
            left += c;
        } else {
            left += c;
        }
    }
}

void CMdParse::solve() {
    mdSolve->solve();
}
