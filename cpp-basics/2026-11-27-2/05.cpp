#include <iostream>

enum class Delivery : int { Lazy=1, Normal=2, Rocket=4 };
bool isKnown(int code) {
    return code == static_cast<int>(Delivery::Lazy) || code == static_cast<int>(Delivery::Normal)
        || code == static_cast<int>(Delivery::Rocket);
}
void printDelivery(Delivery d) {
    switch (d) {
    case Delivery::Lazy: std::cout << "Tomorrow\n"; break;
    case Delivery::Normal: std::cout << "Today\n"; break;
    case Delivery::Rocket: std::cout << "Launch\n"; break;
    default: std::cout << "Unknown delivery\n";
    }
}
int main() {
    int code{};
    if (!(std::cin >> code)) std::cout << "Input error\n";
    else if (!isKnown(code)) std::cout << "Unknown delivery\n";
    else printDelivery(static_cast<Delivery>(code));
    return 0;
}
