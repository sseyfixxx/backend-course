#include <iostream>
#include <string>
#include <cmath>

int main() {
    std::cout << std::boolalpha;
    int year = 2026;
    std::cout << "year: " << year << " (" << sizeof(year) << " байт)\n";
    short floorNumber = 2;
    std::cout << "floorNumber: " << floorNumber << " (" << sizeof(floorNumber) << " байт)\n";
    long long bytes = 10000000000LL;
    std::cout << "bytes: " << bytes << " (" << sizeof(bytes) << " байт)\n";
    unsigned int count = 42;
    std::cout << "count: " << count << " (" << sizeof(count) << " байт)\n";
    float temperature = 18.5f;
    std::cout << "temperature: " << temperature << " (" << sizeof(temperature) << " байт)\n";
    double distance = 3.145;
    std::cout << "distance: " << distance << " (" << sizeof(distance) << " байт)\n";
    char grade = 'A';
    std::cout << "grade: " << grade << " (" << sizeof(grade) << " байт)\n";
    bool active = true;
    std::cout << "active: " << active << " (" << sizeof(active) << " байт)\n";
    std::cout << '\n';
}
