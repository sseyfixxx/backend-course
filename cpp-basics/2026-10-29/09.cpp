#include <iostream>
#include <string>
#include <cmath>

int main() {
    int a,b;
    std::cin >> a >> b;
    std::cout << std::boolalpha << (b!=0 && static_cast<long long>(a)%b==0);
    std::cout << '\n';
}
