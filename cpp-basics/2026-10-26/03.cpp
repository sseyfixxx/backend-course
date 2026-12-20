#include <iostream>
#include <string>
#include <cmath>

int main() {
    int x,y; std::cin >> x >> y;
    std::cout << std::boolalpha;
    std::cout << "x==y: " << (x==y) << '\n';
    std::cout << "x!=y: " << (x!=y) << '\n';
    std::cout << "x<y: " << (x<y) << '\n';
    std::cout << "x>y: " << (x>y) << '\n';
    std::cout << "x<=y: " << (x<=y) << '\n';
    std::cout << "x>=y: " << (x>=y) << '\n';
    std::cout << "(x>0)&&(y>0): " << ((x>0)&&(y>0)) << '\n';
    std::cout << "(x>0)||(y>0): " << ((x>0)||(y>0)) << '\n';
    std::cout << "!(x==y): " << (!(x==y)) << '\n';
    std::cout << '\n';
}
