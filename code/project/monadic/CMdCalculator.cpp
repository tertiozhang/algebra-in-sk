//
// Created by 张逃逃 on 2018/4/5.
//
#include "CMdCalculator.h"
#include "CMdNode.h"

const tree_type CMdCalculator::tree_type_none = 0;
const tree_type CMdCalculator::tree_type_k_i = 1;
const tree_type CMdCalculator::tree_type_s = 2;

CMdCalculator::CMdCalculator() {

}

CMdCalculator::~CMdCalculator() {

}



void CMdCalculator::kTransform(unsigned_long index) {
    CMdNode *rootNode = memory->get(index);
    unsigned_long leftIndex = rootNode->getLeft();
    unsigned_long rightIndex = rootNode->getRight();
    CMdNode *leftNode = memory->get(leftIndex);
    unsigned_long xIndex = leftNode->getRight();
    unsigned_long copyXIndex = memory->copyTree(xIndex);
    CMdNode *copyNode = memory->get(copyXIndex);

    memory->freeTree(leftIndex);
    memory->freeTree(rightIndex);

    rootNode->setLeft(copyNode->getLeft());
    rootNode->setRight(copyNode->getRight());
    memory->freeNode(copyXIndex);//释放复制的节点
}

void CMdCalculator::iTransform(unsigned_long index) {
    CMdNode *rootNode = memory->get(index);
    unsigned_long zIndex = rootNode->getRight();
    CMdNode *zNode = memory->get(zIndex);
    unsigned_long leftIndex = rootNode->getLeft();
    memory->freeTree(leftIndex);
    rootNode->setLeft(zNode->getLeft());
    rootNode->setRight(zNode->getRight());
    memory->freeNode(zIndex);
}

void CMdCalculator::sTransform(unsigned_long index) {
    CMdNode *rootNode = memory->get(index);
    //1把y的兄弟节点与z节点交换
    unsigned_long z_index = rootNode->getRight();//z的数组角标
    unsigned_long leftIndex = rootNode->getLeft();
    CMdNode *leftNode = memory->get(leftIndex);
    unsigned_long y_brother_index = leftNode->getLeft();//y的兄弟节点角标
    rootNode->setRight(y_brother_index);
    leftNode->setLeft(z_index);
    //2交换 z y
    unsigned_long y_index = leftNode->getRight();//y的角标
    leftNode->setRight(z_index);
    leftNode->setLeft(y_index);
    //3.交换 x s
    CMdNode *root_rightNode = memory->get(y_brother_index);//root右节点
    unsigned_long s_index = root_rightNode->getLeft();//s节点角标
    root_rightNode->setLeft(root_rightNode->getRight());
    root_rightNode->setRight(s_index);
    //4.把z的内容复制到s
    CMdNode *zNode = memory->get(z_index);
    CMdNode *sNode = memory->get(s_index);
    unsigned_long copyZindex = memory->copyTree(z_index);
    CMdNode *copyZNode = memory->get(copyZindex);
    sNode->setLeft(copyZNode->getLeft());
    sNode->setRight(copyZNode->getRight());
    memory->freeNode(copyZindex);//释放复制的节点
    //5.交换x y
    CMdNode *y_node = memory->get(y_index);
    CMdNode *x_node = memory->get(root_rightNode->getLeft());
    unsigned_long y_left = y_node->getLeft();
    unsigned_long y_right = y_node->getRight();
    y_node->setLeft(x_node->getLeft());
    y_node->setRight(x_node->getRight());
    x_node->setLeft(y_left);
    x_node->setRight(y_right);
}

point_type CMdCalculator::pointType(unsigned_long index) {
    CMdNode *node = memory->get(index);
    if (node->isTree()) {
        unsigned_long leftIndex1 = node->getLeft();
        CMdNode *leftNode1 = memory->get(leftIndex1);
        if (leftNode1->isTree()) {
            unsigned_long leftIndex2 = leftNode1->getLeft();
            CMdNode *leftNode2 = memory->get(leftIndex2);
            if (leftNode2->isKNode()) {
                return CMdPoint::type_k;
            } else if (leftNode2->isTree()) {
                unsigned_long leftIndex3 = leftNode2->getLeft();
                CMdNode *leftNode3 = memory->get(leftIndex3);
                if (leftNode3->isSNode()) {
                    unsigned_long rightIndex3 = leftNode2->getRight();
                    CMdNode *rightNode3 = memory->get(rightIndex3);
                    if (rightNode3->isKNode()) {
                        return CMdPoint::type_i;
                    } else {
                        return CMdPoint::type_s;
                    }
                } else {
                    return CMdPoint::type_none;
                }
            } else {
                return CMdPoint::type_none;
            }
        } else {
            return CMdPoint::type_none;
        }
    } else {
        return CMdPoint::type_none;
    }
}

CMdPoint CMdCalculator::getPoint(unsigned_long index) {
    point_type type = pointType(index);
    if (type == CMdPoint::type_k || type == CMdPoint::type_i) {
        CMdPoint point(index, type);
        return point;
    } else if (type == CMdPoint::type_s) {
        CMdNode *node = memory->get(index);
        unsigned_long rightIndex = node->getRight();
        CMdPoint rightPoint = getPoint(rightIndex);
        if (rightPoint.type == CMdPoint::type_k || rightPoint.type == CMdPoint::type_i) {
            return rightPoint;
        } else if (rightPoint.type == CMdPoint::type_s) {
            unsigned_long leftIndex = node->getLeft();
            CMdPoint leftPoint = getPoint(leftIndex);
            if (leftPoint.type == CMdPoint::type_k || leftPoint.type == CMdPoint::type_i) {
                return leftPoint;
            } else {
                return rightPoint;
            }
        } else {
            unsigned_long leftIndex = node->getLeft();
            CMdPoint leftPoint = getPoint(leftIndex);
            if (leftPoint.type != CMdPoint::type_none) {
                return leftPoint;
            } else {
                CMdPoint point(index, type);
                return point;
            }

        }
    } else {
        CMdNode *node = memory->get(index);
        if (node->isTree()) {
            unsigned_long rightIndex = node->getRight();
            CMdPoint rightPoint = getPoint(rightIndex);
            if (rightPoint.type == CMdPoint::type_k || rightPoint.type == CMdPoint::type_i) {
                return rightPoint;
            } else if (rightPoint.type == CMdPoint::type_s) {
                unsigned_long leftIndex = node->getLeft();
                CMdPoint leftPoint = getPoint(leftIndex);
                if (leftPoint.type == CMdPoint::type_k || leftPoint.type == CMdPoint::type_i) {
                    return leftPoint;
                } else {
                    return rightPoint;
                }
            } else {
                unsigned_long leftIndex = node->getLeft();
                CMdPoint leftPoint = getPoint(leftIndex);
                return leftPoint;
            }
        } else {
            CMdPoint point(-1, CMdPoint::type_none);
            return point;
        }
    }
}

CMdPoint CMdCalculator::getPoint2(unsigned_long index) {
    point_type type = pointType(index);
    if (type != CMdPoint::type_none) {
        CMdPoint point(index, type);
        return point;
    } else {
        CMdNode *node = memory->get(index);
        if (node->isTree()) {
            unsigned_long leftIndex = node->getLeft();
            CMdPoint leftPoint = getPoint(leftIndex);
            if (leftPoint.type != CMdPoint::type_none) {
                return leftPoint;
            } else {
                unsigned_long rightIndex = node->getRight();
                CMdPoint rightPoint = getPoint(rightIndex);
                if (rightPoint.type != CMdPoint::type_none) {
                    return rightPoint;
                } else {
                    CMdPoint point(-1, CMdPoint::type_none);
                    return point;
                }
            }
        } else {
            CMdPoint point(-1, CMdPoint::type_none);
            return point;
        }
    }
}

bool CMdCalculator::equalTree(unsigned_long tree1, unsigned_long tree2) {
    CMdNode *node1 = memory->get(tree1);
    CMdNode *node2 = memory->get(tree2);
    if (node1->isTree() && node2->isTree()) {
        unsigned_long node1LeftIndex = node1->getLeft();
        unsigned_long node1RightIndex = node1->getRight();
        unsigned_long node2LeftIndex = node2->getLeft();
        unsigned_long node2RightIndex = node2->getRight();
        return equalTree(node1LeftIndex, node2LeftIndex) &&
               equalTree(node1RightIndex, node2RightIndex);
    } else if (node1->isLeafNode() && node2->isLeafNode()) {
        return node1->getRight() == node2->getRight();
    } else {
        return false;
    }
}

void CMdCalculator::getAllPoint(unsigned_long index, vector<CMdPoint> &vector1) {
    CMdNode *node = memory->get(index);
    if (node->isTree()) {
        point_type type = pointType(index);
        if (type != CMdPoint::type_none) {
            CMdPoint point(index, type);
            vector1.push_back(point);
        }
        unsigned_long leftIndex = node->getLeft();
        unsigned_long rightIndex = node->getRight();
        getAllPoint(leftIndex, vector1);
        getAllPoint(rightIndex, vector1);
    } else {
        return;
    }
}

tree_type CMdCalculator::scan(unsigned_long index) {
    CMdNode *node = memory->get(index);
    if (node->isTree()) {
        point_type point_type1 = pointType(index);
        if (point_type1 == CMdPoint::type_k || point_type1 == CMdPoint::type_i) {
            return tree_type_k_i;
        } else if (point_type1 == CMdPoint::type_s) {
            unsigned_long left = node->getLeft();
            unsigned_long right = node->getRight();
            tree_type leftTreeType = scan(left);
            tree_type rightTreeType = scan(right);
            if (leftTreeType == tree_type_k_i || rightTreeType == tree_type_k_i) {
                return tree_type_k_i;
            } else {
                return tree_type_s;
            }
        } else {
            unsigned_long left = node->getLeft();
            unsigned_long right = node->getRight();
            tree_type leftTreeType = scan(left);
            tree_type rightTreeType = scan(right);
            if (leftTreeType == tree_type_k_i || rightTreeType == tree_type_k_i) {
                return tree_type_k_i;
            } else if (leftTreeType == tree_type_none && rightTreeType == tree_type_none) {
                return tree_type_none;
            } else {
                return tree_type_s;
            }
        }
    } else {
        return tree_type_none;
    }
}

int CMdCalculator::getLength(unsigned_long index) {
    CMdNode *node = memory->get(index);
    if (node->isLeafNode()) {
        return 1;
    } else {
        return getLength(node->getLeft()) + getLength(node->getRight());
    }
}