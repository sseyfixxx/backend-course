#include <iostream>

using CookieCount = int;
using Money = int;
namespace settings {
constexpr CookieCount minCookies{1}, maxCookies{40};
constexpr Money unitPrice{7}, serviceFee{5};
}
bool isValid(CookieCount count) { return count >= settings::minCookies && count <= settings::maxCookies; }
Money total(CookieCount count) { return isValid(count) ? count * settings::unitPrice + settings::serviceFee : -1; }
int main() {
    int entered{};
    if (!(std::cin >> entered)) { std::cout << "Input error\n"; return 0; }
    const CookieCount count{entered};
    const Money amount = total(count);
    if (amount < 0) std::cout << "Invalid order\n";
    else std::cout << "Total: " << amount << '\n';
    return 0;
}
