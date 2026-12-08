from itertools import *

k=0
for i in product('ГЕПАРД', repeat=5):
    word = ''.join(i)
    if word.count('Г') == 1 and word[0] != 'А' and word[-1] != 'Е':
        k+=1
print(k)
answer = 2200

#

from tests.conftest import result_register

if answer is not Ellipsis:
    print(result_register(8, 8, answer, '5249ee8e0cff02ad6b4cc0ee0e50b7d1'))
