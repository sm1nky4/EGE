from itertools import *

k=0
for i in product('ВЕКНО', repeat = 5):
    word = ''.join(i)
    k+=1
    if word[0] == 'О':
        print(k)
        break