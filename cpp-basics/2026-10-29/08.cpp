#include <iostream>
#include <string>
#include <cmath>

int main() {
    int a,b,c;
    std::cin >> a >> b >> c;
    int m;
    if (a>b) {
        if (a>c) m=a; else m=c;
    } else {
        if (b>c) m=b; else m=c;
    }
    std::cout << m << ' ' << (a>b ? (a>c?a:c) : (b>c?b:c));
    std::cout << '\n';
}
