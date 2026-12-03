import re

def palin(s):
    st = s.lower()
    words = re.findall(r'\b\w+\b', st)
    res = ''.join(words)
    return res

s = input("Введите предложение: ")
if palin(s) == palin(s)[::-1]:
    print("Ваше предложение - палиндром")
else:
    print("Ваше предложение - не палиндром")
