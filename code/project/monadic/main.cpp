#include <iostream>
#include <fstream>
#include <thread>
#include <sys/time.h>
#include <signal.h>
#include "CMdParse.h"

using namespace std;
CMdParse *parse;

void my_exit();

void init() {
    string commandStr;
    cin >> commandStr;
    parse = new CMdParse(commandStr);
}

int main() {
    init();
    int t = time(0);

    parse->parseFile();
    parse->solve();

    my_exit();

    t = time(0) - t;
    cout << "耗时 " << to_string(t) << " 秒" << endl;
    return 0;
}

void my_exit() {
    delete parse;
}