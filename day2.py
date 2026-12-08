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

DISTANCES = {}

# builds dict containing all distances between each points
# if (r, o) = 1     then    (o, r) = 6 - (r, o) 
for i in range(len_p):
    char1 = pattern[i]
    for j in range(i, len_p):
        char2 = pattern[j]
        DISTANCES[(char1, char2)] = j-i
        DISTANCES[(char2, char1)] = 6-DISTANCES[char1, char2]


def distance(input):
    curr = "r"
    res = 0

    for char in input:
        res += DISTANCES[(curr, char)]
        curr = char

    return res

INPUT = os.getenv('DAY2_INPUT')

print(distance(INPUT))

######### Part 2 #########

# we need to reorder the input in the reverse order of the pattern from r to o
# new pattern rvbgyo so example: vrvbvg -> rvvvbg
# count the occurence of each char in pattern then rebuild string
counts = {}

for char in INPUT:
    if char not in counts:
        counts[char] = 1
    else:
        counts[char] += 1

res = ""

for char in "rvbgyo":
    if char not in counts:
        continue
    res += ''.join([str(char) for _ in range(counts[char])])

print(distance(res))