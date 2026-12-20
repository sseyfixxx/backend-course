#include <iostream>
#include <string>
#include <cmath>

int main() {
    std::string text;
    std::cin >> text;
    try {
        std::size_t end;
        int x=std::stoi(text,&end);
        if (end!=text.size()) return 1;
        long long triple=3LL*x;
        std::cout << triple << ' ' << std::to_string(triple) << ' ' << std::stod("3.14");
    } catch (const std::exception& e) {
        std::cerr << "Некорректное число";
        return 1;
    }
    std::cout << '\n';
}
