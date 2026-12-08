import os
from dotenv import load_dotenv

load_dotenv()

DATA = [int(x) for x in os.getenv('DAY1_INPUT').split(',')]

count = {}
res = []

for el in DATA:
    if el not in count:
        count[el] = 1
    else:
        count[el] += 1

for el in count.keys():
    if len(res) < 3:
        res.append(el)

    for r in res:
        if count[el] < count[r]:
            res.remove(r)
            res.append(el)
            break



print(res)
print(res[0] * res[1] * res[2])
