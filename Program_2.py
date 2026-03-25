def sumevenfibonacci(n):
    a, b = 0, 1
    total = 0
    while a <= n:
        if a % 2 == 0:
            total += a
        a, b = b, a + b
    return total

q = print(sumevenfibonacci(4000000))
print(q)