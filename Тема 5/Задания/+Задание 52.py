for n in range(1, 10000):
    binary = bin(n)[2:]
    one1 = binary[1::2].count('1')
    one2 = binary[::2].count('0')
    b = abs(one1 - one2)
    if b == 5:
        print(n)
        break

answer = 1023

#

from tests.conftest import result_register

if answer is not Ellipsis:
    print(result_register(5, 52, answer, 'ce5140df15d046a66883807d18d0264b'))
