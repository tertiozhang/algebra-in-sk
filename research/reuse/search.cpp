// Programs are binary application trees. A macro is expanded before execution.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

constexpr int S=0, K=1, L=2, R=3, M=4, APP=5;
constexpr int LIMIT=64, BUDGET=862118; // all plain SK trees through nine leaves
struct Term { int x, y; };
struct Pool {
    vector<Term> nodes = vector<Term>(APP);
    int app(int x,int y) {
        nodes.push_back({x,y});
        return int(nodes.size())-1;
    }
    string show(int t) const {
        if(t<APP) return string(1, "SKLRM"[t]);
        return "(" + show(nodes[t].x) + show(nodes[t].y) + ")";
    }
    // Leaf count, then increasing left subtree size, then left and right order.
    vector<int> generate(vector<int> atoms, int budget) {
        vector<vector<int>> level={{},atoms};
        vector<int> order=atoms;
        for(int n=2;int(order.size())<budget;++n) {
            level.emplace_back();
            for(int i=1;i<n;++i) for(int a:level[i]) for(int b:level[n-i]) {
                int t=app(a,b);
                level[n].push_back(t);
                order.push_back(t);
                if(int(order.size())==budget) return order;
            }
        }
        return order;
    }
};

// Head reduction on an immutable DAG. The stack has the next argument at the top.
// Only a bare L or R counts as a result. Exhausting fuel is an unknown.
struct Machine {
    Pool &pool;
    int ff;
    explicit Machine(Pool &p):pool(p),ff(p.app(S,K)) {}
    int observe(int t,int a,int b,int &cost) {
        const int base=int(pool.nodes.size());
        int args[1024]={R,L,b,a};
        int count=4;
        for(int n=0;;++n) {
            while(t>=APP) {
                if(count==1024) throw runtime_error("spine overflow");
                auto node=pool.nodes[t];
                args[count++]=node.y;
                t=node.x;
            }
            if(t==M) throw runtime_error("unexpanded macro");
            if(t==L||t==R||count<(t==K?2:3)||n==LIMIT) {
                pool.nodes.resize(base);
                cost+=n;
                if(!count&&(t==L||t==R)) return t==L;
                return n==LIMIT ? -2 : -1;
            }
            int x=args[--count], y=args[--count];
            if(t==S) {
                int z=args[--count];
                args[count++]=pool.app(y,z);
                args[count++]=z;
            }
            t=x;
        }
    }
    int table(int t,int &cost) {
        int mask=0;
        for(int a:{ff,K}) for(int b:{ff,K}) {
            int bit=observe(t,a,b,cost);
            if(bit<0) return bit;
            mask=2*mask+bit;
        }
        return mask;
    }
};

int main() {
    Pool plain,aug;
    auto sk=plain.generate({S,K},BUDGET);
    auto with_macro=aug.generate({S,K,M},BUDGET);
    // Find AND without any library, then compare with every three-leaf control.
    vector<int> macros={-1};
    for(int i=6;i<22;++i) macros.push_back(sk[i]);
    for(int macro:macros) {
        const Pool &syntax=macro<0?plain:aug;
        const auto &terms=macro<0?sk:with_macro;
        Pool expanded;
        vector<int> ids={S,K,L,R,-1};
        auto expand=[&](const Pool &from, int last) {
            for(int i=ids.size();i<=last;++i) {
                auto [a,b]=from.nodes[i];
                ids.push_back(expanded.app(ids[a],ids[b]));
            }
        };
        if(macro>=0) {
            expand(plain,macro);
            int m=ids[macro];
            ids={S,K,L,R,m};
        }
        expand(syntax,terms.back());
        Machine machine(expanded);
        array<int,16> first{};
        int unknown=0, invalid=0;
        int64_t cost=0;
        const string name=macro<0?"base":plain.show(macro);
        for(int i=0;i<BUDGET;++i) {
            int work=0, mask=machine.table(ids[terms[i]],work);
            cost+=work;
            if(mask==-2) ++unknown;
            else if(mask<0) ++invalid;
            else if(!first[mask]) {
                first[mask]=i+1;
                cout<<"hit "<<name<<" "<<mask<<" "<<i+1<<" "<<cost<<" "
                    <<syntax.show(terms[i])<<" "<<expanded.show(ids[terms[i]])<<"\n";
            }
            if(i+1==1000||i+1==10000||i+1==100000||i+1==BUDGET) {
                cout<<"budget "<<name<<" "<<i+1<<" "<<cost<<" "<<unknown<<" "<<invalid<<"\n";
            }
        }
    }
}
