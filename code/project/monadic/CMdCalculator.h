//
// Created by 张逃逃 on 2018/4/5.
//

#ifndef MONADIC_CMDBINARYTREE_H
#define MONADIC_CMDBINARYTREE_H

#include <vector>
#include "CMdGlobal.h"
#include "CMdPoint.h"

using namespace std;
typedef int tree_type;

class CMdCalculator {
public:
    static const tree_type tree_type_none;
    static const tree_type tree_type_k_i;
    static const tree_type tree_type_s;

    CMdCalculator();

    ~CMdCalculator();

    void kTransform(unsigned_long index);

    void sTransform(unsigned_long index);

    void iTransform(unsigned_long index);

    /**
     * 判断两棵树是否相等（结构相同&&对应sk相同）
     * @param node1
     * @param node2
     * @return
     */
    bool equalTree(unsigned_long tree1, unsigned_long tree2);


    /**
     * 一个节点的类型  s|k|i|none
     * @param index
     * @return
     */
    point_type pointType(unsigned_long index);

    /**
     * 获取一棵树的一个算点 优先返回K|I算点 其次S算点
     * @param index
     * @return
     */
    CMdPoint getPoint(unsigned_long index);

    /**
     * 获取一棵树的一个算点
     * @param index
     * @return
     */
    CMdPoint getPoint2(unsigned_long index);

    /**
     * 获取一颗树的所有算点
     * @param index    树
     * @param vector1  算点集合
     */
    void getAllPoint(unsigned_long index, vector<CMdPoint> &vector1);

    /**
     * 扫描一棵树，判断是否含有K|I算点，或者不含算点，或者只含S算点
     * @param index
     * @return
     */
    tree_type scan(unsigned_long index);
    /**
     * 获取一棵树的长度
     * @param index
     * @return
     */
    int getLength(unsigned_long index);
};


#endif //MONADIC_CMDBINARYTREE_H