#include <iostream>
#include <string>
#include <cmath>

int main() {
    char op; double a,b;
    std::cin >> op >> a >> b;
    switch (op) {
    case '+': std::cout << a+b; break;
    case '-': std::cout << a-b; break;
    case '*': std::cout << a*b; break;
    case '/':
        if (std::fabs(b)<1e-9) std::cout << "нулевой делитель";
        else std::cout << a/b;
        break;
    default: std::cout << "неверная операция";
    }
    std::cout << '\n';
}
