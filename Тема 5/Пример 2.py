b = set()
for n in range(10, 1000):
    binary = bin(n)[2:]
    if binary[0] == "1":
        binary = binary[1:].lstrip('0')
    if binary == '':
        r = 0
    else:
        r = int(binary, 2)
    a = n - r
    b.add(a)
print(len(b))