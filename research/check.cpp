// Link against the archived classes. Run without changing any archived files.
#include "CMdCircle.h"
#include "CMdProduceSK.h"
#include "CMdStringToTree.h"
#include "CMdTreeToString.h"
#include <fstream>
#include <iostream>
#include <unordered_set>

int main(int argc, char **argv) {
    CMdCircle detector;
    CMdTreeToString show;
    CMdStringToTree parser;
    CMdProduceSK generator(8);  // 8 applications, hence at most 9 leaves.
    const auto root = memory->newNode();
    memory->get(root)->build_S();
    std::unordered_set<std::string> seen;
    int loops = 0;
    do {
        if (!seen.insert(show.toString(root)).second) return 1;
        if (detector.hasCircle(root)) {
            ++loops;
            std::cout << "Loop: " << show.toString(root) << std::endl;
        }
    } while (generator.carry(root));
    memory->freeTree(root);
    std::cout << seen.size() << " distinct terms, " << loops << " loop(s)" << std::endl;
    if (seen.size() != 862118 || loops != 1) return 2;

    for (int i = 1; i < argc; ++i) {
        std::ifstream input(argv[i]);
        if (!input) return 3;
        std::string line;
        int n = 0, ok = 0;
        const std::string prefix = "环：";
        while (std::getline(input, line)) {
            if (line.compare(0, prefix.size(), prefix) == 0)
                line = line.substr(prefix.size(), line.find(" 长度为") - prefix.size());
            if (line.empty() || line.front() != '(') continue;
            const auto before = memory->stk_index;
            const auto t = parser.stringToTree(line);
            ++n;
            if (detector.hasCircle(t)) ++ok;
            memory->freeTree(t);
            if (memory->stk_index != before) return 4;
        }
        if (!n) return 5;
        std::cout << argv[i] << "  " << ok << "/" << n << std::endl;
    }
}
