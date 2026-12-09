//
// Created by 张逃逃 on 2018/5/30.
//

#include "CMdSourceBuilder.h"


CMdSourceBuilder::CMdSourceBuilder() {
    outfile.open("all_sk.md", ios::out);
//    outfile_sk.open("sk.md", ios::out);
//    outfile_abandon.open("source_abandon_sk.md", ios::out);
    int length = 6;
    char *str = new char[length];
    str[0] = LEFT_PARENTHESIS_CHAR;
    str[1] = QUESTION_MARK_CHAR;
    str[2] = SPACE_CHAR;
    str[3] = QUESTION_MARK_CHAR;
    str[4] = RIGHT_PARENTHESIS_CHAR;
    str[5] = '\0';
    StringHelper *sHelper = new StringHelper(str, 1, length, 2, FALSE, FALSE);
    list = new Node(sHelper, NULL);
    lastNode = list;
    num = 0;
    time_new = 0;
    time_for = 0;
}

CMdSourceBuilder::~CMdSourceBuilder() {
    outfile.close();
//    outfile_sk.close();
//    outfile_abandon.close();
    time_new = 0;
    time_for = 0;
}

unsigned long long CMdSourceBuilder::build() {
    while (list != NULL) {
        StringHelper *sHelper = list->value;
//        solve_1(sHelper);
        solve(sHelper);
        delete sHelper;
        Node *temp = list->next;
        delete list;
        list = temp;
    }
    return num;
}

void CMdSourceBuilder::buildQuestionMarkStr(char *str, unsigned char index) {
    str[index] = LEFT_PARENTHESIS_CHAR;
    str[index + 1] = QUESTION_MARK_CHAR;
    str[index + 2] = SPACE_CHAR;
    str[index + 3] = QUESTION_MARK_CHAR;
    str[index + 4] = RIGHT_PARENTHESIS_CHAR;
}

void CMdSourceBuilder::abandonK(StringHelper *sHelper) {
    unsigned char index = sHelper->index;
    unsigned char length = sHelper->length;
    unsigned char effective_length = sHelper->effective_length;
    //申请字符串内存
    char *s_s = NULL;
    newString(&s_s, length);
    char *s_k = NULL;
    newString(&s_k, length);
    char *s_question_mark = NULL;
    newString(&s_question_mark, length + 4);
    char *question_mark_s = NULL;
    newString(&question_mark_s, length + 4);
    char *question_mark_k = NULL;
    newString(&question_mark_k, length + 4);
    char *question_mark_qm = NULL;
    newString(&question_mark_qm, length + 8);
    unsigned char temp_first = 0;
    MY_BOOL temp_isSTree = FALSE;
    MY_BOOL temp_isKTree = FALSE;

    uint64_t begin_for = CMdTimeCounter::perf_counter();
    for (unsigned char i = 0; i < length; i++) {
        if (i < index) {
            s_s[i] = sHelper->str[i];
            s_k[i] = sHelper->str[i];
            s_question_mark[i] = sHelper->str[i];
            question_mark_s[i] = sHelper->str[i];
            question_mark_k[i] = sHelper->str[i];
            question_mark_qm[i] = sHelper->str[i];
        } else if (i == index) {
            s_s[i] = S_CHAR;
            s_k[i] = S_CHAR;
            s_question_mark[i] = S_CHAR;

            buildQuestionMarkStr(question_mark_s, i);

            buildQuestionMarkStr(question_mark_k, i);

            buildQuestionMarkStr(question_mark_qm, i);
        } else if (i == (index + 1)) {
            s_s[i] = SPACE_CHAR;
            s_k[i] = SPACE_CHAR;
            s_question_mark[i] = SPACE_CHAR;
            question_mark_s[i + 4] = SPACE_CHAR;
            question_mark_k[i + 4] = SPACE_CHAR;
            question_mark_qm[i + 4] = SPACE_CHAR;
        } else if (i == (index + 2)) {
            s_s[i] = S_CHAR;
            s_k[i] = K_CHAR;
            buildQuestionMarkStr(s_question_mark, i);

            question_mark_s[i + 4] = S_CHAR;
            question_mark_k[i + 4] = K_CHAR;

            buildQuestionMarkStr(question_mark_qm, i + 4);
        } else {
            char temp_char = sHelper->str[i];
            if (temp_char == QUESTION_MARK_CHAR && temp_first == 0) {
                temp_first = i;
                temp_isKTree = (LEFT_PARENTHESIS_CHAR == sHelper->str[i - 2]);
                if (temp_isKTree) {
                    temp_isSTree = (LEFT_PARENTHESIS_CHAR == sHelper->str[i - 3]);
                }
            }
            s_s[i] = temp_char;
            s_k[i] = temp_char;
            s_question_mark[i + 4] = temp_char;
            question_mark_s[i + 4] = temp_char;
            question_mark_k[i + 4] = temp_char;
            question_mark_qm[i + 8] = temp_char;
        }
    }
    uint64_t end_for = CMdTimeCounter::perf_counter();
    time_for += (end_for - begin_for);

    uint64_t begin_new = CMdTimeCounter::perf_counter();
    if (temp_first == 0) {
        num += 2;
//        outfile_abandon << s_s << endl;
//        outfile_abandon << s_k << endl;
        delete[] s_s;
        delete[] s_k;
    } else {

        StringHelper *s_sHelper = new StringHelper(s_s, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        StringHelper *s_kHelper = new StringHelper(s_k, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        Node *s_kNode = new Node(s_kHelper, NULL);
        Node *s_sNode = new Node(s_sHelper, s_kNode);
        lastNode->next = s_sNode;
        lastNode = s_kNode;

    }
    if (effective_length + 1 > LENGTH) {
        delete[] s_question_mark;
        delete[] question_mark_s;
        delete[] question_mark_k;
        delete[] question_mark_qm;
    } else {
        StringHelper *s_qmHelper = new StringHelper(s_question_mark, index + 3, length + 4,
                                                    effective_length + 1, FALSE, FALSE);

        MY_BOOL isSTree = FALSE;
        if (index - 2 >= 0) {
            isSTree = (LEFT_PARENTHESIS_CHAR == question_mark_s[index - 2]);
        }

        StringHelper *qm_sHelper = new StringHelper(question_mark_s, index + 1, length + 4,
                                                    effective_length + 1, isSTree, TRUE);
        StringHelper *qm_kHelper = new StringHelper(question_mark_k, index + 1, length + 4,
                                                    effective_length + 1, isSTree, TRUE);
        Node *qm_kNode = new Node(qm_kHelper, NULL);
        Node *qm_sNode = new Node(qm_sHelper, qm_kNode);
        Node *s_qmNode = new Node(s_qmHelper, qm_sNode);
        lastNode->next = s_qmNode;
        lastNode = qm_kNode;
        if (effective_length + 2 > LENGTH) {
            delete[] question_mark_qm;
        } else {
            StringHelper *qm_qmHelper = new StringHelper(question_mark_qm, index + 1, length + 8,
                                                         effective_length + 2, isSTree, TRUE);
            Node *qm_qmNode = new Node(qm_qmHelper, NULL);
            lastNode->next = qm_qmNode;
            lastNode = qm_qmNode;
        }

    }
    uint64_t end_new = CMdTimeCounter::perf_counter();
    time_new += (end_new - begin_new);
}

void CMdSourceBuilder::buildAll(StringHelper *sHelper) {
    unsigned char index = sHelper->index;
    unsigned char length = sHelper->length;
    unsigned char effective_length = sHelper->effective_length;

    char *s_s = NULL;
    newString(&s_s, length);
    char *s_k = NULL;
    newString(&s_k, length);
    char *k_s = NULL;
    newString(&k_s, length);
    char *k_k = NULL;
    newString(&k_k, length);
    char *s_question_mark = NULL;
    newString(&s_question_mark, length + 4);
    char *k_question_mark = NULL;
    newString(&k_question_mark, length + 4);
    char *question_mark_s = NULL;
    newString(&question_mark_s, length + 4);
    char *question_mark_k = NULL;
    newString(&question_mark_k, length + 4);
    char *question_mark_qm = NULL;
    newString(&question_mark_qm, length + 8);
    unsigned char temp_first = 0;
    MY_BOOL temp_isSTree = FALSE;
    MY_BOOL temp_isKTree = FALSE;

    uint64_t begin_for = CMdTimeCounter::perf_counter();
    for (unsigned char i = 0; i < length; i++) {
        if (i < index) {
            s_s[i] = sHelper->str[i];
            s_k[i] = sHelper->str[i];
            k_s[i] = sHelper->str[i];
            k_k[i] = sHelper->str[i];
            s_question_mark[i] = sHelper->str[i];
            k_question_mark[i] = sHelper->str[i];
            question_mark_s[i] = sHelper->str[i];
            question_mark_k[i] = sHelper->str[i];
            question_mark_qm[i] = sHelper->str[i];
        } else if (i == index) {
            s_s[i] = S_CHAR;
            s_k[i] = S_CHAR;
            k_s[i] = K_CHAR;
            k_k[i] = K_CHAR;
            s_question_mark[i] = S_CHAR;
            k_question_mark[i] = K_CHAR;

            buildQuestionMarkStr(question_mark_s, i);

            buildQuestionMarkStr(question_mark_k, i);

            buildQuestionMarkStr(question_mark_qm, i);
        } else if (i == (index + 1)) {
            s_s[i] = SPACE_CHAR;
            s_k[i] = SPACE_CHAR;
            k_s[i] = SPACE_CHAR;
            k_k[i] = SPACE_CHAR;
            s_question_mark[i] = SPACE_CHAR;
            k_question_mark[i] = SPACE_CHAR;
            question_mark_s[i + 4] = SPACE_CHAR;
            question_mark_k[i + 4] = SPACE_CHAR;
            question_mark_qm[i + 4] = SPACE_CHAR;
        } else if (i == (index + 2)) {
            s_s[i] = S_CHAR;
            s_k[i] = K_CHAR;
            k_s[i] = S_CHAR;
            k_k[i] = K_CHAR;
            buildQuestionMarkStr(s_question_mark, i);
            buildQuestionMarkStr(k_question_mark, i);

            question_mark_s[i + 4] = S_CHAR;
            question_mark_k[i + 4] = K_CHAR;

            buildQuestionMarkStr(question_mark_qm, i + 4);
        } else {
            char temp_char = sHelper->str[i];
            if (temp_char == QUESTION_MARK_CHAR && temp_first == 0) {
                temp_first = i;
                temp_isKTree = (LEFT_PARENTHESIS_CHAR == sHelper->str[i - 2]);
                if (temp_isKTree) {
                    temp_isSTree = (LEFT_PARENTHESIS_CHAR == sHelper->str[i - 3]);
                }
            }
            s_s[i] = temp_char;
            s_k[i] = temp_char;
            k_s[i] = temp_char;
            k_k[i] = temp_char;
            s_question_mark[i + 4] = temp_char;
            k_question_mark[i + 4] = temp_char;
            question_mark_s[i + 4] = temp_char;
            question_mark_k[i + 4] = temp_char;
            question_mark_qm[i + 8] = temp_char;
        }
    }
    uint64_t end_for = CMdTimeCounter::perf_counter();
    time_for += (end_for - begin_for);

    uint64_t begin_new = CMdTimeCounter::perf_counter();
    if (temp_first == 0) {
        num += 4;
//        outfile_abandon << s_s << endl;
//        outfile_abandon << s_k << endl;
//        outfile_abandon << k_s << endl;
//        outfile_abandon << k_k << endl;
        delete[] s_s;
        delete[] s_k;
        delete[] k_s;
        delete[] k_k;
    } else {
        StringHelper *s_sHelper = new StringHelper(s_s, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        StringHelper *s_kHelper = new StringHelper(s_k, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        StringHelper *k_sHelper = new StringHelper(k_s, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        StringHelper *k_kHelper = new StringHelper(k_k, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        Node *k_kNode = new Node(k_kHelper, NULL);
        Node *k_sNode = new Node(k_sHelper, k_kNode);
        Node *s_kNode = new Node(s_kHelper, k_sNode);
        Node *s_sNode = new Node(s_sHelper, s_kNode);
        lastNode->next = s_sNode;
        lastNode = k_kNode;
    }
    if (effective_length + 1 > LENGTH) {
        delete[] s_question_mark;
        delete[] k_question_mark;
        delete[] question_mark_s;
        delete[] question_mark_k;
        delete[] question_mark_qm;
    } else {
        StringHelper *s_qmHelper = new StringHelper(s_question_mark, index + 3, length + 4,
                                                    effective_length + 1, FALSE, FALSE);
        StringHelper *k_qmHelper = new StringHelper(k_question_mark, index + 3, length + 4,
                                                    effective_length + 1, FALSE, FALSE);

        MY_BOOL isSTree = FALSE;
        if (index - 2 >= 0) {
            isSTree = (LEFT_PARENTHESIS_CHAR == question_mark_s[index - 2]);
        }
        StringHelper *qm_sHelper = new StringHelper(question_mark_s, index + 1, length + 4,
                                                    effective_length + 1, isSTree, TRUE);
        StringHelper *qm_kHelper = new StringHelper(question_mark_k, index + 1, length + 4,
                                                    effective_length + 1, isSTree, TRUE);
        Node *qm_kNode = new Node(qm_kHelper, NULL);
        Node *qm_sNode = new Node(qm_sHelper, qm_kNode);
        Node *k_qmNode = new Node(k_qmHelper, qm_sNode);
        Node *s_qmNode = new Node(s_qmHelper, k_qmNode);
        lastNode->next = s_qmNode;
        lastNode = qm_kNode;
        if (effective_length + 2 > LENGTH) {
            delete[] question_mark_qm;
        } else {
            StringHelper *qm_qmHelper = new StringHelper(question_mark_qm, index + 1, length + 8,
                                                         effective_length + 2, isSTree, TRUE);
            Node *qm_qmNode = new Node(qm_qmHelper, NULL);
            lastNode->next = qm_qmNode;
            lastNode = qm_qmNode;
        }
    }
    uint64_t end_new = CMdTimeCounter::perf_counter();
    time_new += (end_new - begin_new);
}


void CMdSourceBuilder::newString(char **str, int length) {
    uint64_t begin = CMdTimeCounter::perf_counter();

    *str = new char[length]();

    uint64_t end = CMdTimeCounter::perf_counter();
    time_new += (end - begin);
}

void CMdSourceBuilder::abandonS_and_K(StringHelper *sHelper) {
    unsigned char index = sHelper->index;
    unsigned char length = sHelper->length;
    unsigned char effective_length = sHelper->effective_length;
    char *s_s = NULL;
    newString(&s_s, length);
    char *s_question_mark = NULL;
    newString(&s_question_mark, length + 4);
    char *question_mark_s = NULL;
    newString(&question_mark_s, length + 4);
    char *question_mark_k = NULL;
    newString(&question_mark_k, length + 4);
    char *question_mark_qm = NULL;
    newString(&question_mark_qm, length + 8);

    unsigned char temp_first = 0;
    MY_BOOL temp_isSTree = FALSE;
    MY_BOOL temp_isKTree = FALSE;
    uint64_t begin_for = CMdTimeCounter::perf_counter();
    for (unsigned char i = 0; i < length; i++) {
        if (i < index) {
            s_s[i] = sHelper->str[i];
            s_question_mark[i] = sHelper->str[i];
            question_mark_s[i] = sHelper->str[i];
            question_mark_k[i] = sHelper->str[i];
            question_mark_qm[i] = sHelper->str[i];
        } else if (i == index) {
            s_s[i] = S_CHAR;
            s_question_mark[i] = S_CHAR;

            buildQuestionMarkStr(question_mark_s, i);

            buildQuestionMarkStr(question_mark_k, i);

            buildQuestionMarkStr(question_mark_qm, i);
        } else if (i == (index + 1)) {
            s_s[i] = SPACE_CHAR;
            s_question_mark[i] = SPACE_CHAR;
            question_mark_s[i + 4] = SPACE_CHAR;
            question_mark_k[i + 4] = SPACE_CHAR;
            question_mark_qm[i + 4] = SPACE_CHAR;
        } else if (i == (index + 2)) {
            s_s[i] = S_CHAR;
            buildQuestionMarkStr(s_question_mark, i);

            question_mark_s[i + 4] = S_CHAR;
            question_mark_k[i + 4] = K_CHAR;

            buildQuestionMarkStr(question_mark_qm, i + 4);
        } else {
            char temp_char = sHelper->str[i];
            if (temp_char == QUESTION_MARK_CHAR && temp_first == 0) {
                temp_first = i;
                temp_isKTree = (LEFT_PARENTHESIS_CHAR == sHelper->str[i - 2]);
                if (temp_isKTree) {
                    temp_isSTree = (LEFT_PARENTHESIS_CHAR == sHelper->str[i - 3]);
                }
            }
            s_s[i] = temp_char;
            s_question_mark[i + 4] = temp_char;
            question_mark_s[i + 4] = temp_char;
            question_mark_k[i + 4] = temp_char;
            question_mark_qm[i + 8] = temp_char;
        }
    }
    uint64_t end_for = CMdTimeCounter::perf_counter();
    time_for += (end_for - begin_for);

    uint64_t begin_new = CMdTimeCounter::perf_counter();
    if (temp_first == 0) {
        num += 1;
//        outfile_abandon << s_s << endl;
        delete[] s_s;
    } else {

        StringHelper *s_sHelper = new StringHelper(s_s, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        Node *s_sNode = new Node(s_sHelper, NULL);
        lastNode->next = s_sNode;
        lastNode = s_sNode;
    }
    if (effective_length + 1 > LENGTH) {
        delete[] s_question_mark;
        delete[] question_mark_s;
        delete[] question_mark_k;
        delete[] question_mark_qm;
    } else {
        StringHelper *s_qmHelper = new StringHelper(s_question_mark, index + 3, length + 4,
                                                    effective_length + 1, FALSE, FALSE);
        MY_BOOL isSTree = FALSE;
        if (index - 2 >= 0) {
            isSTree = (LEFT_PARENTHESIS_CHAR == question_mark_s[index - 2]);
        }
        StringHelper *qm_sHelper = new StringHelper(question_mark_s, index + 1, length + 4,
                                                    effective_length + 1, isSTree, TRUE);
        StringHelper *qm_kHelper = new StringHelper(question_mark_k, index + 1, length + 4,
                                                    effective_length + 1, isSTree, TRUE);
        Node *qm_kNode = new Node(qm_kHelper, NULL);
        Node *qm_sNode = new Node(qm_sHelper, qm_kNode);
        Node *s_qmNode = new Node(s_qmHelper, qm_sNode);
        lastNode->next = s_qmNode;
        lastNode = qm_kNode;
        if (effective_length + 2 > LENGTH) {
            delete[] question_mark_qm;
        } else {
            StringHelper *qm_qmHelper = new StringHelper(question_mark_qm, index + 1, length + 8,
                                                         effective_length + 2, isSTree, TRUE);
            Node *qm_qmNode = new Node(qm_qmHelper, NULL);
            lastNode->next = qm_qmNode;
            lastNode = qm_qmNode;
        }
    }
    uint64_t end_new = CMdTimeCounter::perf_counter();
    time_new += (end_new - begin_new);
}

void CMdSourceBuilder::solve_1(StringHelper *sHelper) {
    MY_BOOL isSTree = sHelper->isSTree;
    MY_BOOL isKTree = sHelper->isKTree;
    if (isSTree) {
        abandonS_and_K(sHelper);
    } else {
        if (isKTree) {
            abandonK(sHelper);
        } else {
            buildAll(sHelper);
        }
    }
}

void CMdSourceBuilder::solve(StringHelper *sHelper) {
    unsigned char index = sHelper->index;
    unsigned char length = sHelper->length;
    unsigned char effective_length = sHelper->effective_length;
    MY_BOOL isSTree = sHelper->isSTree;
    MY_BOOL isKTree = sHelper->isKTree;
    char *s_s = new char[length]();
    char *s_k = new char[length]();
    char *k_s = new char[length]();
    char *k_k = new char[length]();
    char *s_question_mark = new char[length + 4]();
    char *k_question_mark = new char[length + 4]();
    char *question_mark_s = new char[length + 4]();
    char *question_mark_k = new char[length + 4]();
    char *question_mark_qm = new char[length + 8]();
    unsigned char temp_first = 0;
    MY_BOOL temp_isSTree = FALSE;
    MY_BOOL temp_isKTree = FALSE;
    for (unsigned char i = 0; i < length; i++) {
        if (i < index) {
            s_s[i] = sHelper->str[i];
            s_k[i] = sHelper->str[i];
            k_s[i] = sHelper->str[i];
            k_k[i] = sHelper->str[i];
            s_question_mark[i] = sHelper->str[i];
            k_question_mark[i] = sHelper->str[i];
            question_mark_s[i] = sHelper->str[i];
            question_mark_k[i] = sHelper->str[i];
            question_mark_qm[i] = sHelper->str[i];
        } else if (i == index) {
            s_s[i] = S_CHAR;
            s_k[i] = S_CHAR;
            k_s[i] = K_CHAR;
            k_k[i] = K_CHAR;
            s_question_mark[i] = S_CHAR;
            k_question_mark[i] = K_CHAR;

            question_mark_s[i] = LEFT_PARENTHESIS_CHAR;
            question_mark_s[i + 1] = QUESTION_MARK_CHAR;
            question_mark_s[i + 2] = SPACE_CHAR;
            question_mark_s[i + 3] = QUESTION_MARK_CHAR;
            question_mark_s[i + 4] = RIGHT_PARENTHESIS_CHAR;

            question_mark_k[i] = LEFT_PARENTHESIS_CHAR;
            question_mark_k[i + 1] = QUESTION_MARK_CHAR;
            question_mark_k[i + 2] = SPACE_CHAR;
            question_mark_k[i + 3] = QUESTION_MARK_CHAR;
            question_mark_k[i + 4] = RIGHT_PARENTHESIS_CHAR;

            question_mark_qm[i] = LEFT_PARENTHESIS_CHAR;
            question_mark_qm[i + 1] = QUESTION_MARK_CHAR;
            question_mark_qm[i + 2] = SPACE_CHAR;
            question_mark_qm[i + 3] = QUESTION_MARK_CHAR;
            question_mark_qm[i + 4] = RIGHT_PARENTHESIS_CHAR;
        } else if (i == (index + 1)) {
            s_s[i] = SPACE_CHAR;
            s_k[i] = SPACE_CHAR;
            k_s[i] = SPACE_CHAR;
            k_k[i] = SPACE_CHAR;
            s_question_mark[i] = SPACE_CHAR;
            k_question_mark[i] = SPACE_CHAR;
            question_mark_s[i + 4] = SPACE_CHAR;
            question_mark_k[i + 4] = SPACE_CHAR;
            question_mark_qm[i + 4] = SPACE_CHAR;
        } else if (i == (index + 2)) {
            s_s[i] = S_CHAR;
            s_k[i] = K_CHAR;
            k_s[i] = S_CHAR;
            k_k[i] = K_CHAR;
            s_question_mark[i] = LEFT_PARENTHESIS_CHAR;
            s_question_mark[i + 1] = QUESTION_MARK_CHAR;
            s_question_mark[i + 2] = SPACE_CHAR;
            s_question_mark[i + 3] = QUESTION_MARK_CHAR;
            s_question_mark[i + 4] = RIGHT_PARENTHESIS_CHAR;

            k_question_mark[i] = LEFT_PARENTHESIS_CHAR;
            k_question_mark[i + 1] = QUESTION_MARK_CHAR;
            k_question_mark[i + 2] = SPACE_CHAR;
            k_question_mark[i + 3] = QUESTION_MARK_CHAR;
            k_question_mark[i + 4] = RIGHT_PARENTHESIS_CHAR;

            question_mark_s[i + 4] = S_CHAR;
            question_mark_k[i + 4] = K_CHAR;

            question_mark_qm[i + 4] = LEFT_PARENTHESIS_CHAR;
            question_mark_qm[i + 5] = QUESTION_MARK_CHAR;
            question_mark_qm[i + 6] = SPACE_CHAR;
            question_mark_qm[i + 7] = QUESTION_MARK_CHAR;
            question_mark_qm[i + 8] = RIGHT_PARENTHESIS_CHAR;
        } else {
            char temp_char = sHelper->str[i];
            if (temp_char == QUESTION_MARK_CHAR && temp_first == 0) {
                temp_first = i;
                temp_isKTree = (LEFT_PARENTHESIS_CHAR == sHelper->str[i - 2]);
                if (temp_isKTree) {
                    temp_isSTree = (LEFT_PARENTHESIS_CHAR == sHelper->str[i - 3]);
                }
            }

            s_s[i] = temp_char;
            s_k[i] = temp_char;
            k_s[i] = temp_char;
            k_k[i] = temp_char;
            s_question_mark[i + 4] = temp_char;
            k_question_mark[i + 4] = temp_char;
            question_mark_s[i + 4] = temp_char;
            question_mark_k[i + 4] = temp_char;
            question_mark_qm[i + 8] = temp_char;
        }
    }
    if (temp_first == 0) {
        num += 4;
        outfile << s_s << endl;
        outfile << s_k << endl;
        outfile << k_s << endl;
        outfile << k_k << endl;

        delete[] s_s;
        delete[] s_k;
        delete[] k_s;
        delete[] k_k;
    } else {
        StringHelper *s_sHelper = new StringHelper(s_s, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        StringHelper *s_kHelper = new StringHelper(s_k, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        StringHelper *k_sHelper = new StringHelper(k_s, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        StringHelper *k_kHelper = new StringHelper(k_k, temp_first, length, effective_length, temp_isSTree,
                                                   temp_isKTree);
        Node *k_kNode = new Node(k_kHelper, NULL);
        Node *k_sNode = new Node(k_sHelper, k_kNode);
        Node *s_kNode = new Node(s_kHelper, k_sNode);
        Node *s_sNode = new Node(s_sHelper, s_kNode);
        lastNode->next = s_sNode;
        lastNode = k_kNode;
    }
    if (effective_length + 1 > LENGTH) {
        delete[] s_question_mark;
        delete[] k_question_mark;
        delete[] question_mark_s;
        delete[] question_mark_k;
        delete[] question_mark_qm;
    } else {
        StringHelper *s_qmHelper = new StringHelper(s_question_mark, index + 3, length + 4,
                                                    effective_length + 1, FALSE, FALSE);
        StringHelper *k_qmHelper = new StringHelper(k_question_mark, index + 3, length + 4,
                                                    effective_length + 1, FALSE, FALSE);
        MY_BOOL isSTree = FALSE;
        if (index - 2 >= 0) {
            isSTree = (LEFT_PARENTHESIS_CHAR == question_mark_s[index - 2]);
        }
        StringHelper *qm_sHelper = new StringHelper(question_mark_s, index + 1, length + 4,
                                                    effective_length + 1, isSTree, TRUE);
        StringHelper *qm_kHelper = new StringHelper(question_mark_k, index + 1, length + 4,
                                                    effective_length + 1, isSTree, TRUE);
        Node *qm_kNode = new Node(qm_kHelper, NULL);
        Node *qm_sNode = new Node(qm_sHelper, qm_kNode);
        Node *k_qmNode = new Node(k_qmHelper, qm_sNode);
        Node *s_qmNode = new Node(s_qmHelper, k_qmNode);
        lastNode->next = s_qmNode;
        lastNode = qm_kNode;
        if (effective_length + 2 > LENGTH) {
            delete[] question_mark_qm;
        } else {
            StringHelper *qm_qmHelper = new StringHelper(question_mark_qm, index + 1, length + 8,
                                                         effective_length + 2, isSTree, FALSE);
            Node *qm_qmNode = new Node(qm_qmHelper, NULL);
            lastNode->next = qm_qmNode;
            lastNode = qm_qmNode;
        }
    }
}