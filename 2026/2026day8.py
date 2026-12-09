
def rev_string(adder):
    rev_adder = []
    for i in adder:
        rev_adder.insert(0, i)
    return ''.join(rev_adder)

def check_password(phrase):
    phrase_check = phrase[8:]
    n = len(phrase_check)
    half_one = phrase_check[:(n // 2) + 1]
    half_two = phrase_check[n // 2:]
    if len(half_two) > 100 and len(half_two) < 200:
        print(f'{half_one=}')
        print(f'{half_two=}')
    if half_one == half_two and len(phrase_check) > 1:
        return True
    return False

def process_pattern(password, password_start, password_length):
    n = len(password)
    ans = password[(n % (100000000000000 + password_start)) - 1: ((n % (100000000000000 + password_start)) + password_length - 1)]
    return ans

def part_one():

    seed = 'gncqthjs'
    password_start = 1391
    password_length = 16
    password = seed
    idx = 0

    while len(password) < (1391 + 16):
        if idx == 0:
            password_add = password[0]
        else:
            password_add = password[idx:idx + idx + 1]
        adder = rev_string(password_add)
        password = password + adder
        idx += 1

    print(f'Part One: {password[password_start - 1:password_start + password_length - 1]}')

def part_two():

    seed = 'gncqthjs'
    password_start = 1391
    password_length = 16
    password = seed
    idx = 0

    while len(password) < (100000000000000 + password_start + password_length):
        if idx == 0:
            password_add = password[0]
        else:
            password_add = password[idx: idx + idx + 1]
        adder = rev_string(password_add)
        password = password + adder
        idx += 1
        pattern = check_password(password)
        if pattern:
            ans = process_pattern(password[:len(password) // 2], password_start, password_length)
            print(f'Part Two: {ans}')
            break

part_one()
part_two()