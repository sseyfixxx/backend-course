#include <iostream>
#include <string>
#include <cmath>

int main() {
    double a,b;
    std::cin >> a >> b;
    if (std::fabs(a-b)<1e-9) std::cout << "равны";
    else std::cout << (a>b?a:b);
    std::cout << '\n';
}
