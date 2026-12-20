#include <iostream>

using Code = int;
enum class Action : int { Launch=1, Snack=3 };
enum class State : int { Ready=1, Sleep=3 };
namespace settings { constexpr Code firstCode{1}, secondCode{3}; }
bool isKnown(Code code) { return code == settings::firstCode || code == settings::secondCode; }
namespace station {
void show(Action a) {
    switch (a) {
    case Action::Launch: std::cout << "Action: Launch\n"; break;
    case Action::Snack: std::cout << "Action: Snack\n"; break;
    default: std::cout << "Unknown code\n";
    }
}
void show(State s) {
    switch (s) {
    case State::Ready: std::cout << "State: Ready\n"; break;
    case State::Sleep: std::cout << "State: Sleep\n"; break;
    default: std::cout << "Unknown code\n";
    }
}
}
int main() {
    int mode{}, entered{};
    if (!(std::cin >> mode >> entered)) { std::cout << "Input error\n"; return 0; }
    const Code code{entered};
    if (mode != 1 && mode != 2) std::cout << "Unknown mode\n";
    else if (!isKnown(code)) std::cout << "Unknown code\n";
    else if (mode == 1) station::show(static_cast<Action>(code));
    else station::show(static_cast<State>(code));
    return 0;
}
