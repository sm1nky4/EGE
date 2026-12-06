from string import printable


def f(x):
    s = ''
    while x > 0:
        s = printable[x % 2] + s
        x = x // 2
    return s


for n in range(1, 1000):
    r = f(n)
    r = r + f(n % 4)
    r = int(r, 2)
    if r > 100:
        print(n)
        break



answer = 26

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(5, 14, answer, '1f0e3dad99908345f7439f8ffabdffc4'))