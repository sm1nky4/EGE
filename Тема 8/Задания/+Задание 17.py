from itertools import *

k = 0
b = '1357'
c = '2468'
a = '12345678'
for i in product(b, c, b, c, b, c, b, c, b, c, b):
    num = ''.join(i)
    if (num.count('1') <= 4 and num.count('2') <= 4 and num.count('3') <= 4 and num.count('4') <= 4
            and num.count('5') <= 4 and num.count('6') <= 4 and num.count('7') <= 4 and num.count('8') <= 4):
        k += 1
for i in product(c, b, c, b, c, b, c, b, c, b, c):
    num = ''.join(i)
    if (num.count('1') <= 4 and num.count('2') <= 4 and num.count('3') <= 4 and num.count('4') <= 4
            and num.count('5') <= 4 and num.count('6') <= 4 and num.count('7') <= 4 and num.count('8') <= 4):
        k += 1
print(k)
answer = 8200800

#

from tests.conftest import result_register

if answer is not Ellipsis:
    print(result_register(8, 17, answer, 'd67d496249f30f93dd6a7a6d84701d60'))
