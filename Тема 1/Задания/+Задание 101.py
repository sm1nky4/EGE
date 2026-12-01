from itertools import permutations

table = '13 14 17 23 25 26 31 32 34 35 36 37 41 43 52 53 62 63 67 71 73 76'
graph = 'AC CA AD DA AG GA BC CB BE EB BF FB CD DC CE EC CF FC CG GC FG GF'
print('1 2 3 4 5 6 7 ')
for p in permutations('ABCDEFG'):
    new_graph = table
    for i in range(1, 8):
        new_graph = new_graph.replace(str(i), p[i-1])
    if set(new_graph.split()) == set(graph.split()):
        print(*p)







answer = 67

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(1, 101, answer, '735b90b4568125ed6c3f678819b6e058'))