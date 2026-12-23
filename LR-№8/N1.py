def prime(n):
    return ((n > 1) and (all(n % d != 0 for d in range(2, int(n**0.5 + 1)))))
# функция смотрит: Если число больше 1 и "число n не кратно никакому числу d
# в промежутке от 2 до корня из числа n", выводится True, иначе False
res = []
for i in range(100):
    if prime(i):
        res += [i]

print(res)
