for n in range(1, 10000):
    binary = bin(n)[2:]
    binary_new = ''
    for i in range(len(binary)):
        if binary[i] == '0':
            binary_new += '1'
        else:
            binary_new += '0'
    binary_new = binary_new.lstrip('0')
    if binary_new == '':
        r = 0
    else:
        r = int(binary_new, 2)
    if n - r == 999:
        print(n)
        break

answer = 1011

#

from tests.conftest import result_register

if answer is not Ellipsis:
    print(result_register(5, 5, answer, '7f975a56c761db6506eca0b37ce6ec87'))
