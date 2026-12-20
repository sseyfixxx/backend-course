#include <iostream>
#include <string>
#include <cmath>

int main() {
    int big=300;
    char small=big;
    double d=3.99;
    int i=d;
    std::cout << big << " → " << static_cast<int>(small) << " размеры: " << sizeof(big) << " и " << sizeof(small) << '\n' << d << " → " << i;
    std::cout << '\n';
}
