#include <iostream>
#include <string>
#include <cmath>

int main() {
    int age,student;
    std::cin >> age >> student;
    std::cout << ((age>=65 || (student==1 && age<25)) ? "есть скидка" : "нет скидки");
    std::cout << '\n';
}
