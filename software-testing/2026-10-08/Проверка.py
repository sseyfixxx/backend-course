def mean(values):
    if not values:
        raise ValueError("Пустая выборка")
    return sum(values) / len(values)

assert mean([1, 2]) == 1.5
assert mean([0]) == 0
assert mean([-3, -1]) == -2
try:
    mean([])
except ValueError:
    pass
else:
    raise AssertionError("Ожидался ValueError")
print("4 проверки пройдены")
