#include <iostream>
#include <string>
#include <cmath>

int main() {
    char c;
    std::cin >> c;
    switch (c) {
    case 'a': case 'e': case 'i': case 'o': case 'u':
    case 'A': case 'E': case 'I': case 'O': case 'U':
        std::cout << "гласная"; break;
    default:
        std::cout << ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') ? "согласная" : "не буква");
    }
    std::cout << '\n';
}
