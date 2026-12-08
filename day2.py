import os
from dotenv import load_dotenv

load_dotenv()

### roygbv 
### r -> o = 1
### r -> y = 2
### r -> g = 3
### o -> y = 1
### o -> g = 2
### etc

pattern = "roygbv"
len_p = len(pattern) # 6

distances = {}

# builds dict containing all distances between each points
# if (r, o) = 1     then    (o, r) = 6 - (r, o) 
for i in range(len_p):
    char1 = pattern[i]
    for j in range(i, len_p):
        char2 = pattern[j]
        distances[(char1, char2)] = j-i
        distances[(char2, char1)] = 6-distances[char1, char2]

INPUT = os.getenv('DAY2_INPUT')
curr = "r"
res = 0

for char in INPUT:
    res += distances[(curr, char)]
    curr = char

print(res)