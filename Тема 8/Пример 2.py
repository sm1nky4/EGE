from itertools import *

k = 0
a = 'ЕАИ'
b = 'ГРСМ'
for i in product(a, b, a, b, a, b, a):
    word = ''.join(i)
    if len(set(word)) == len(word):
        k += 1
for i in product(b, a, b, a, b, a, b):
    word = ''.join(i)
    if len(set(word)) == len(word):
        k += 1
print(k)
