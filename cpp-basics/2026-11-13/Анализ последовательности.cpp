#include <iostream>
#include <algorithm>
#include <iomanip>


int main() {
    int n;
    if (!(std::cin >> n) || n < 1 || n > 100) {
        std::cerr << "Ошибка: N должно быть от 1 до 100\n";
        return 1;
    }
    int positive = 0, negative = 0, even = 0, previous = 0, minimum = 0, maximum = 0;
    long long sum = 0;
    bool increasing = true, repeated = false;
    for (int i = 0; i < n; ++i) {
        int value;
        if (!(std::cin >> value)) {
            std::cerr << "Ошибка ввода числа\n";
            return 1;
        }
        positive += value > 0;
        negative += value < 0;
        even += value % 2 == 0;
        sum += value;
        minimum = i == 0 ? value : std::min(value, minimum);
        maximum = i == 0 ? value : std::max(value, maximum);
        if (i > 0) {
            increasing = increasing && previous < value;
            repeated = repeated || previous == value;
        }
        previous = value;
    }
    std::cout << "Введено чисел: " << n << "\nПоложительных: " << positive
              << "\nОтрицательных: " << negative << "\nНулей: " << n-positive-negative
              << "\nЧётных: " << even << "\nНечётных: " << n-even
              << "\nСумма: " << sum << "\nМинимум: " << minimum << "\nМаксимум: " << maximum
              << "\nСреднее: " << std::fixed << std::setprecision(2) << double(sum)/n
              << "\nСумма чётная: " << (sum%2 == 0 ? "да" : "нет")
              << "\nПо возрастанию: " << (increasing ? "да" : "нет")
              << "\nЕсть повтор подряд: " << (repeated ? "да" : "нет") << '\n';
}
