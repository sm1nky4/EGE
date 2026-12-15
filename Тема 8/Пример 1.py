from itertools import *

k = 0
for i in permutations('ОЛЬГА'):
    word = ''.join(i)
    if word[0] != 'Ь' and word.count('ОЬ') == 0 and word.count('АЬ') == 0:
        k += 1
print(k)