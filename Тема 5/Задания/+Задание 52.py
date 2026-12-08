for n in range(1, 10000):
    binary = bin(n)[2:]
    place = 0
    one1 = 0
    one2 = 0
    for i in range(len(binary)):
        place = i + 1
        if place % 2 == 0 and binary[i] == '1':
            one1 += 1
        elif place % 2 != 0 and binary[i] == '0':
            one2 += 1
    b = abs(one1 - one2)
    if b == 5:
        print(n)
        break

answer = 1023

#

from tests.conftest import result_register

if answer is not Ellipsis:
    print(result_register(5, 52, answer, 'ce5140df15d046a66883807d18d0264b'))
