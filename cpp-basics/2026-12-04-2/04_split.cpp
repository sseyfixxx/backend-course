#include <iostream>
#include <algorithm>
#include <iomanip>

void split(int boxes, int capacity, int& full, int& rest) {
    full = boxes / capacity;
    rest = boxes % capacity;
}
int main() {
    int boxes, capacity, full = 0, rest = 0;
    std::cin >> boxes >> capacity;
    if (capacity <= 0) return 1;
    split(boxes, capacity, full, rest);
    std::cout << full << ' ' << rest << '\n';
}
