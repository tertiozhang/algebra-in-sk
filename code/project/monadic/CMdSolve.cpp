//
// Created by 张逃逃 on 2018/9/4.
//

#include "CMdSolve.h"

int CMdSolve::current_index = 3;

CMdSolve::CMdSolve(string file_out) {
    equ_result = false;
    current_equ = 0;
    equ_size = 0;
    calculator = new CMdCalculator();
    treeToString = new CMdTreeToString();
    int i = file_out.rfind("source");
    file_out = file_out.replace(i, 6, "result");
    out.open(file_out, ios::out);
}

CMdSolve::~CMdSolve() {
    delete calculator;
    delete treeToString;
    for (int i = 0; i < equ_size; ++i) {
        CMdEqu *equ = equ_vector[i];
        delete equ;
    }
    equ_vector.clear();
    var_vector.clear();
    free_var_vector.clear();
    var_limit_vector.clear();
    current_equ = 0;
    equ_result = false;
    equ_size = 0;
    out.close();
}

void CMdSolve::solve() {
    if (equ_size == 0) {
        throw std::invalid_argument("CMdSolve::equ_size < 0");
    } else {
        CMdEqu *equ = equ_vector[current_equ];
        bool result = false;
        if (equ->hasFreeVar()) {
            result = equ->find();
        } else {
            result = equ->verify();
        }
        if (result) {
            next();
        } else {
            exit();
        }
    }
}

void CMdSolve::next() {
    current_equ++;
    if (current_equ == equ_size) {
        equ_result = true;
        print();
        current_equ--;
        CMdEqu *equ = equ_vector[current_equ];
        if (equ->hasFreeVar()) {
            bool find = equ->find();
            if (find) {
                next();
            } else {
                last();
            }
        } else {
            last();
        }

    } else {
        CMdEqu *equ = equ_vector[current_equ];
        if (equ->hasFreeVar()) {
            bool find = equ->find();
            if (find) {
                next();
            } else {
                last();
            }
        } else {
            bool v = equ->verify();
            if (v) {
                next();
            } else {
                last();
            }
        }

    }
}

void CMdSolve::last() {
    if (current_equ > 0) {
        current_equ--;
        CMdEqu *equ = equ_vector[current_equ];
        if (equ->hasFreeVar()) {
            bool find = equ->find();
            if (find) {
                next();
            } else {
                last();
            }
        } else {
            last();
        }
    } else {
        exit();
    }
}

void CMdSolve::exit() {
    if (equ_result) {
        out << "equ_result:true" << endl;
    } else {
        out << "equ_result:false" << endl;
    }
    out.flush();
}

void CMdSolve::print() {
    int size = var_vector.size();
    for (int i = 0; i < size; i++) {
        string varName = var_vector[i];
        out << "define:" << varName << "=";
        unsigned_long value = context->getValue(varName);
        out << treeToString->toString(value) << endl;
        out.flush();
    }
}

void CMdSolve::addVar(string string1, string limit) {
    var_vector.push_back(string1);
    var_limit_vector.push_back(stoi(limit));
    unsigned_long index = getVarIndex();
    context->insert(string1, index);
}

void CMdSolve::addEqu(string left, string right) {
    CMdEqu *equ = new CMdEqu();
    unsigned_long leftIndex = stringToTree(left, equ);
    unsigned_long rightIndex = stringToTree(right, equ);
    equ->setLeft(leftIndex);
    equ->setRight(rightIndex);
    equ_vector.push_back(equ);
    equ_size++;
}

void CMdSolve::setDefine(string name_define, string sk_str_define) {
    unsigned_long index = stringToTree(sk_str_define, NULL);
    context->insert(name_define, index);
}

unsigned_long CMdSolve::getVarIndex() {
    unsigned_long index = memory->newNode();
    CMdNode *node = memory->get(index);
    node->build_S();
    return index;
}

unsigned_long CMdSolve::stringToTree(string &string1, CMdEqu *const equ) {
    if ('(' == string1[0]) {
        int len = 0;
        return parseStr(string1, equ, &len);
    } else {
        return checkWord(string1, equ);
    }
}

unsigned_long CMdSolve::parseStr(string &string1, CMdEqu *const equ, int *index) {
    vector<unsigned_long> vector1;
    int num = 0;
    string word;
    char ch;
    int length = string1.length();
    for (int i = 1; i < length; i++) {
        ch = string1[i];
        if (ch == ')') {
            if (!word.empty()) {
                num++;
                vector1.push_back(checkWord(word, equ));
                word.clear();
            }
            *index = i;
            for (int j = 0; j < num - 1; j++) {
                unsigned_long index = memory->newNode();
                CMdNode *node = memory->get(index);
                unsigned_long left = vector1[0];
                unsigned_long right = vector1[1];
                node->setLeft(left);
                node->setRight(right);
                vector1.erase(vector1.begin());
                vector1.erase(vector1.begin());
                vector1.insert(vector1.begin(), index);
            }
            return vector1[0];
        } else if (ch == ' ') {
            if (!word.empty()) {
                num++;
                vector1.push_back(checkWord(word, equ));
                word.clear();
            }
        } else if ((ch >= 'a' && ch <= 'z') || (ch >= 'A' && ch <= 'Z')) {
            word += ch;
        } else if (ch == '(') {
            num++;
            int len = 0;
            string substr = string1.substr(i);
            vector1.push_back(parseStr(substr, equ, &len));
            i = i + len;
        }
    }
}

int CMdSolve::findInVector(vector<string> &vector1, string &word) {
    int size = vector1.size();
    for (int i = 0; i < size; i++) {
        string tem = vector1[i];
        if (tem == word) {
            return i;
        }
    }
    return -1;
}

unsigned_long CMdSolve::checkWord(string &word, CMdEqu *const equ) {
    if (word == "s" || word == "S") {
        unsigned_long index = memory->newNode();
        CMdNode *node = memory->get(index);
        node->build_S();
        return index;
    } else if (word == "k" || word == "K") {
        unsigned_long index = memory->newNode();
        CMdNode *node = memory->get(index);
        node->build_K();
        return index;
    } else {
        if (context->contain(word)) {
            unsigned_long index = context->getValue(word);
            if (equ != NULL) {
                int i1 = findInVector(var_vector, word);
                int i2 = findInVector(free_var_vector, word);
                if (i1 != -1 && i2 == -1) {//在var_vector并且不在free_var_vector里说明是一个自由变量
                    free_var_vector.push_back(word);
                    equ->addFreeVar(index, var_limit_vector[i1]);
                }
            }
            return index;
        } else {
            unsigned_long index = memory->newNode();
            CMdNode *node = memory->get(index);
            node->setLeft(0);
            node->setRight(current_index);
            context->insert(word, index);
            current_index++;
            return index;
        }
    }
}