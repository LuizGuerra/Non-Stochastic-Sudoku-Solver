import collections

sudoku_game = """
xxx xxx 9xx
3xx x71 xxx
x42 xxx xx1

xxx x5x x1x
51x 7xx 2x9
8xx 16x 5xx

xx6 x45 xx2
27x x19 68x
xx8 xxx xxx
"""[1:-1]

# Start
_game = sudoku_game \
    .replace(' ', '|') \
    .replace('\n\n', '\n---|---|---\n') \
    .split('\n')
# [ print(x) for x in _game ]

sudoku_game = sudoku_game.replace(' ', '').replace('\n\n', '\n').split('\n')
# [ print(x) for x in sudoku_game ]

def print_game(board):
    def format_row(s):
        return '|'.join([s[x*3:x*3+3] for x in range(3)])

    _board = [ format_row(row) for row in board]
    for i in range(2, 0, -1):
        _board.insert(i*3, "---|---|---")
    print()
    [ print(x) for x in _board ]
    print()

print_game(sudoku_game)

def get_row(i):
    return sudoku_game[i]

def get_col(i):
    return ''.join([sudoku_game[j][i] for j in range(9)])

def get_block(i, j):
    _i = int(i/3)
    _j = int(j/3)
    # print(f'{_i}, {_j}')
    r1 = get_row(_i*3)     [_j*3: _j*3 + 3]
    r2 = get_row((_i*3) +1)[_j*3: _j*3 + 3]
    r3 = get_row((_i*3) +2)[_j*3: _j*3 + 3]
    return  r1 + r2 + r3

# Expects block index (min 0,0) (max 2,2)
def get_block_of_blocks(block_i, block_j, blocks):
    _i = block_i*3
    _j = block_j*3
    _blocks = [b[_j:_j+3] for b in blocks[_i: _i+3]]
    return _blocks


def get_row_nums(i):
    return [ int(x) for x in list(sudoku_game[i].replace('x', '')) ]

def get_col_nums(i):
    return [ int(x) for x in list(get_col(i).replace('x', '')) ]

def get_block_nums(i, j):
    _block = get_block(i, j).replace('x', '')
    return [ int(x) for x in list(_block) ]

def find_odds(arr1, arr2, arr3):
    _nums = set([1,2,3,4,5,6,7,8,9])
    _s1 = set(arr1)
    _s2 = set(arr2)
    _s3 = set(arr3)
    return list(_nums - _s1 - _s2 - _s3)

def find_single_digit_in_block(block):
    # Find unique digits in set
    _arr = set()
    _repeated = set()
    _d = dict()
    for i in range(3):
        for j in range(3):
            for e in block[i][j]:
                # if number already appeared
                if e in _arr:
                    _repeated.add(e)
                # if is new number
                else:
                    _arr.add(e)
                    # preload position if ends up being an unique one
                    _d[e] = (i, j)
    _unique = _arr - _repeated
    # print(block)

    
    # Get positions and return tuple <digit, (x,y)>
    r = []
    for digit in (_unique):
        r.append((digit, _d[digit]))
    return r


def find_lines_in_block():
    # create a mask for each digit
    # if shows up only in row 1
    pass

# Line -> String
# Index -> The element in the row you want to change
# Target: The new element at that index you want
def inline_replace(line, index, target):
    _line = list(line)
    _line[index] = target
    return ''.join(_line)

def update_number(i, j, target):
    sudoku_game[i] = inline_replace(sudoku_game[i], j, str(target))

def naive_round() -> bool:
    _flag = False
    for i in range(9):
        for j in range(9):
            if sudoku_game[i][j] == 'x':
                _rows = get_row_nums(i)
                _cols = get_col_nums(j)
                _block = get_block_nums(i, j)
                _odds = find_odds(_rows, _cols, _block)
                # print(f'[{i}][{j}] {_odds}')
                if len(_odds) == 1:
                    print(f'Modification at {i}x{j}')
                    update_number(i, j, f'{_odds[0]}')
                    _flag = True
    return _flag

def notation_round() -> bool:
    _flag = False

    # Find number in each slot
    possible_slots = []
    for i in range(9):
        _slots = []
        for j in range(9):
            if sudoku_game[i][j] == 'x':
                _rows = get_row_nums(i)
                _cols = get_col_nums(j)
                _block = get_block_nums(i, j)
                _odds = find_odds(_rows, _cols, _block)
                # print(f'[{i}][{j}] {_odds}')
                if len(_odds) == 1:
                    print(f'Modification at {i}x{j}')
                    sudoku_game[i] = inline_replace(sudoku_game[i], j, f'{_odds[0]}')
                    _flag = True
                    _slots.append([])
                else:
                    # print(f'New slot at at {i}x{j}: {_odds}')
                    _slots.append(_odds)
            else:
                _slots.append([])

        possible_slots.append(_slots)
        _slots = []

    if _flag:
        return _flag

    # Go over slots through each block
    for line in range(3):
        for column in range(3):
            _curr = get_block_of_blocks(line, column, possible_slots)
            _singles = find_single_digit_in_block(_curr)
            for s in _singles:
                _r = line*3 + s[1][0]
                _c = column*3 + s[1][1]
                update_number(_r, _c, s[0])
                print(f'Modification at {_r}x{_c}: {s}')
                _flag = True

    return _flag


# First try to solve with simple solver
flag = True
while flag:
    flag = naive_round()

print_game(sudoku_game)

# Then try to solve with notation solver
flag = True
while flag:
    flag = notation_round()
    print_game(sudoku_game)

# print_game(sudoku_game)


# hard
# xx4 6xx xxx
# 7x2 xx3 6xx
# 65x 1xx x92

# x28 9x7 xxx
# 4x9 xxx 28x
# xxx 2xx 3x9

# 136 xxx 728
# xxx x16 x3x
# xxx xxx x6x

# easy
# 9x8 xxx 42x
# xxx 9x2 387
# 274 xx3 15x

# xx7 21x x4x
# 392 xx4 x18
# xx1 836 xx2

# xx9 3x8 76x
# x4x 795 23x
# 7xx x6x xx5