import os
from dotenv import load_dotenv

load_dotenv()

INPUT = os.getenv('DAY3_INPUT').strip().split('\n')


print(INPUT)

# #.###
# .##.#
# ##.##
# .#.#.
# .##.#

def num_squares(row: int, col: int) -> int:
    """ Number of squares whose top-left corner is the tree at (row, col)
    
    If there is a tree at (row, col+offset) then there must be
    a tree (row+offset, col) and (row+offset, col+offset) to make a square
    """
    num = 0
    for x in range(col+1, len(INPUT[0])):
        offset = x-col
        if row+offset >= len(INPUT):
            break
        if INPUT[row][x] == '#' and INPUT[row+offset][x] == '#' and INPUT[row+offset][col] == '#':
            num += 1
    return num

def num_rotated_squares(row: int, col: int) -> int:
    """ Number of tilted squares whose top-left corner is the tree at (row, col)

    The corners are named as if the square was tilted upright
    So top-left is the top most point on a tilted square

    If top-right corner is at (r, c) where r > row and c > col
    Then bottom-left is at (row + (c-col), col - (r-row))
    And bottom right is at (r + (c-col), col-(r-row)+(c-col))
    """

    H, W = len(INPUT), len(INPUT[0])
    num = 0

    for r in range(row+1, H):
        row_offset = r-row
        for c in range(col+1, W):
            col_offset = c-col
            
            corners = [
                (r, c), # top-right
                (row+col_offset, col-row_offset), # bottom-left
                (r+col_offset, col-row_offset+col_offset) # bottom-right
            ]
            
            if all(0 <= corner[0] < H and 0 <= corner[1] < W and INPUT[corner[0]][corner[1]] == '#'
                   for corner in corners):
                num+=1
                    
    return num


res = 0
for row in range(len(INPUT)-1):
    for col in range(len(INPUT[0])):
        if INPUT[row][col] == '#':
            res += num_squares(row, col)
            res += num_rotated_squares(row, col)

print(res)