//
// Created by 张逃逃 on 2018/7/6.
//

#ifndef MONADIC_CMDPRODUCESK_H
#define MONADIC_CMDPRODUCESK_H

#include "CMdNode.h"
#include "CMdGlobal.h"


/**
 * 生成limit以内所有的sk可能组合
 */
class CMdProduceSK {
private:

    /**
     * 重置一颗树 把所有叶节点置为s
     * @param root  树的根节点
     */
    void resetTree(CMdNode *rootNode);

    /**
     * s进位 s->k
     * @param rootNode
     * @return
     */
    bool s_carry(CMdNode *rootNode);

    /**
     * k进位 k->(s s)
     * @param rootNode
     * @return
     */
    bool k_carry(CMdNode *rootNode);

    int my_limit;
public:
    /**
     * 进位
     * @param limit 括号个数
     * @param root  树根节点
     * @return      true代表进位成功，false反之
     */
    bool carry(unsigned_long index);

    CMdProduceSK(int limit);

    ~CMdProduceSK();
};


#endif //MONADIC_CMDPRODUCESK_H
