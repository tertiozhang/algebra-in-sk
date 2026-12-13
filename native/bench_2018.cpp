// Timing harness only. Link the original classes unchanged, never use their
// shortcut as a standard S/K step. Exclude parsing and initial pool creation.
#include "CMdCalculator.h"
#include <cassert>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <vector>
extern "C" {
#include "sk.h"
}

CMdMemory *memory = new CMdMemory();
CMdContext *context = nullptr;
static CMdCalculator calc;
static sk_pool pool;

static unsigned materialize(sk_id t) {
    auto i=memory->newNode();
    auto *node=memory->get(i);
    if (t==SK_S) node->build_S();
    else if (t==SK_K) node->build_K();
    else {
        node->setLeft(materialize(pool.nodes[t].left));
        node->setRight(materialize(pool.nodes[t].right));
    }
    return i;
}

static bool same(unsigned i, sk_id t) {
    auto *n=memory->get(i);
    if (t==SK_S) return n->isSNode();
    if (t==SK_K) return n->isKNode();
    return n->isTree() && same(n->getLeft(),pool.nodes[t].left)
                       && same(n->getRight(),pool.nodes[t].right);
}

static unsigned leftmost(unsigned i) {
    auto *node=memory->get(i);
    if (!node->isTree()) return 0;
    if (calc.pointType(i)!=CMdPoint::type_none) return i;
    auto a=leftmost(node->getLeft());
    return a ? a : leftmost(node->getRight());
}

// Screen once, before timing. Compare only reducible terms with the same
// redex choices throughout, no fused I, and a checked full normal form.
static int old_run(unsigned root, bool screen) {
    for (int n=0;n<=64;n++) {
        auto p=calc.getPoint(root);
        if (p.type==CMdPoint::type_none) return n;
        if (screen && (p.index!=leftmost(root) || calc.getLength(root)>4096)) return -1;
        if (p.type==CMdPoint::type_k) calc.kTransform(p.index);
        else if (p.type==CMdPoint::type_s) calc.sTransform(p.index);
        else return -1;
    }
    return -1;
}

static double now() {
    return std::chrono::duration<double,std::milli>(
        std::chrono::steady_clock::now().time_since_epoch()).count();
}

int main() {
    if (!sk_init(&pool)) return 1;
    std::vector<sk_id> level[9], jobs;
    level[1]={SK_S,SK_K};
    for (int n=2;n<=8;n++) for (int i=1;i<n;i++)
        for (auto a:level[i]) for (auto b:level[n-i]) level[n].push_back(sk_app(&pool,a,b));
    const auto base=pool.count;
    uint64_t steps=0;
    for (auto &row:level) for (auto t:row) {
        auto i=materialize(t);
        int n=old_run(i,true);
        if (n>0) {
            auto r=sk_checked(&pool,t,64);
            assert(r.status==SK_OK && r.steps==unsigned(n) && same(i,r.root));
            jobs.push_back(t);
            steps+=n;
            pool.count=base;
        }
        memory->freeTree(i);
    }
    std::printf("screened %zu %llu\n",jobs.size(),(unsigned long long)steps);
    for (int rep=0;rep<8;rep++) {
        std::vector<unsigned> roots;
        for (auto t:jobs) roots.push_back(materialize(t));
        double a=now();
        uint64_t done=0;
        for (auto i:roots) done+=old_run(i,false);
        double b=now();
        assert(done==steps);
        double ms[2];
        for (int checked=0;checked<=1;checked++) {
            done=0;
            auto fn=checked?sk_checked:sk_stack;
            double start=now();
            for (auto t:jobs) {
                auto r=fn(&pool,t,64);
                assert(r.status==SK_OK);
                done+=r.steps;
                pool.count=base;
            }
            ms[checked]=now()-start;
            assert(done==steps);
        }
        for (auto i:roots) memory->freeTree(i);
        if (rep) std::printf("%.4f %.4f %.4f\n",b-a,ms[0],ms[1]);
    }
    sk_destroy(&pool);
    delete memory;
}
