//
// Created by 张逃逃 on 2018/4/4.
//

#ifndef MONADIC_CMDNODE_H
#define MONADIC_CMDNODE_H


typedef unsigned int unsigned_long;

class CMdNode {

private:
    unsigned_long left;
    unsigned_long right;


public:
    static const int S;
    static const int K;
    static const int EMPTY;

    CMdNode();

    ~CMdNode();

    unsigned_long getLeft() const;

    unsigned_long getRight() const;

    void setLeft(unsigned_long left);

    void setRight(unsigned_long right);

    void free();

    bool isSNode();

    void build_S();

    bool isKNode();

    void build_K();

    bool isLeafNode();

    bool isTree();

};


#endif //MONADIC_CMDNODE_H
