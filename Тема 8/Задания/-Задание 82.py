from itertools import product

otv=[]
k=0
for i in product(sorted('СТРОКА'), repeat = 5):
    word = ''.join(i)
    k+=1
    if word[0] != 'А' and word[0] != 'Т' and word[0] != 'С' and word.count('О') == 0:
        if k % 2 == 0:
            print(k)








answer = 5184

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(8, 82, answer, '7ffb4e0ece07869880d51662a2234143'))