//
// Created by 张逃逃 on 2018/7/10.
//

#include "CMdStringToTree.h"

const char CMdStringToTree::RIGHT_BRACKET = ')';
int CMdStringToTree::current_index = 3;

CMdStringToTree::CMdStringToTree() {
}

unsigned_long CMdStringToTree::stringToTree(string &string1) {
    string word;
    stack<unsigned_long> stk;
    char ch;
    int length = string1.length();
    string::size_type sizeType = string1.find(")");
    if (sizeType != string::npos) {
        for (int i = 0; i < length; ++i) {
            ch = string1[i];
            if (ch == RIGHT_BRACKET) {
                if (!word.empty()) {
                    checkWord(word, stk);
                    word.clear();
                }
                unsigned_long index = memory->newNode();
                CMdNode *node = memory->get(index);
                unsigned_long right = stk.top();
                stk.pop();
                unsigned_long left = stk.top();
                stk.pop();
                node->setLeft(left);
                node->setRight(right);
                stk.push(index);
            } else if (ch == ' ') {
                if (!word.empty()) {
                    checkWord(word, stk);
                    word.clear();
                }
            } else if ((ch >= 'a' && ch <= 'z') || (ch >= 'A' && ch <= 'Z')) {
                word += ch;
            }
        }
    } else {
        checkWord(string1, stk);
    }

    unsigned_long index = stk.top();
    stk.pop();
    return index;
}


void CMdStringToTree::checkWord(string &word, stack<unsigned_long> &stk) {
    if (word == "s" || word == "S") {
        unsigned_long index = memory->newNode();
        CMdNode *node = memory->get(index);
        node->build_S();
        stk.push(index);
    } else if (word == "k" || word == "K") {
        unsigned_long index = memory->newNode();
        CMdNode *node = memory->get(index);
        node->build_K();
        stk.push(index);
    } else {
        if (context->contain(word)) {
            unsigned_long index = context->getValue(word);
            unsigned_long copyTreeIndex = memory->copyTree(index);
            stk.push(copyTreeIndex);
        } else {
            unsigned_long index = memory->newNode();
            CMdNode *node = memory->get(index);
            node->setLeft(0);
            node->setRight(current_index);
            context->insert(word, index);
            unsigned_long copyTreeIndex = memory->copyTree(index);
            stk.push(copyTreeIndex);
            current_index++;
        }
    }
}
