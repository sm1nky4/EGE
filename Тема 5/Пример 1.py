for n in range(100, 1000):
    binary = bin(n)[2:]
    for i in range(3):
        if binary.count('0') == binary.count('1'):
            binary = binary + binary[-1]
        elif binary.count('0') > binary.count('1'):
            binary = binary + '1'
        else:
            binary = binary + '0'
    r = int(binary, 2)
    if r % 4 == 0:
        print(n)
        break