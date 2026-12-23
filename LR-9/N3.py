def fibonachi():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonachi()

for i in range(15):
    print(f'{next(fib)}')
