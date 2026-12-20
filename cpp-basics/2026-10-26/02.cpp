#include <iostream>
#include <string>
#include <cmath>

int main() {
    int left,right;
    std::cin >> left >> right;
    long long a=left, b=right;
    { long long copy=a; copy += b; std::cout << "+ " << (a+b) << " / += " << copy << '\n'; }
    { long long copy=a; copy -= b; std::cout << "- " << (a-b) << " / -= " << copy << '\n'; }
    { long long copy=a; copy *= b; std::cout << "* " << (a*b) << " / *= " << copy << '\n'; }
    if (b!=0) { long long copy=a; copy /= b; std::cout << "/ " << (a/b) << " / /= " << copy << '\n'; }
    if (b!=0) { long long copy=a; copy %= b; std::cout << "% " << (a%b) << " / %= " << copy << '\n'; }
    if (b==0) std::cout << "Деление и остаток не определены";
    std::cout << '\n';
}
