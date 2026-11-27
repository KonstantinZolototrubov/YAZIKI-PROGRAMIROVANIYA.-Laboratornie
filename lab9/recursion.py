def factorial_rec(n):
    if n == 0:
        return 1
    return n * factorial_rec(n - 1)

def factorial_iter(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

for i in range(21):
    assert factorial_rec(i) == factorial_iter(i)

print("Рекурсивный и итеративный факториалы совпадают для 0-20.")
