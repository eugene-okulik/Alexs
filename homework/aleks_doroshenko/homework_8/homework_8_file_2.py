def fibonacci():
    a = 0
    b = 1
    while True:
        yield a
        c = a + b
        a = b
        b = c

fib = fibonacci()

for i in range(1, 100001):
    number = next(fib)

    if i in (5, 200, 1000, 100000):
        print(f'{i}-е число Фибоначчи: {number}')






