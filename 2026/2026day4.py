from collections import defaultdict

def partOne():
    data = open('Advent of Code Inputs/2026day4.txt').read().split('\n')
    total_length = 0

    def check_if_fully_damaged(barcode):
        colors = 'roygbv'
        for instruction in barcode:
            if instruction in colors:
                return False
        return True

    def confirm_sets(rows):
        n = len(rows)
        for i in range(len(rows)):
            items = set()
            for color in rows[i]:
                items.add(color)
            if len(items) > 2 or (len(items) == 2 and '?' not in items):
                return False
        return True

    def process_damaged_barcode(barcode):
        if (len(set(barcode)) == 1) or (len(set(barcode)) == 2 and ('?' in barcode)):
            return 1
        else:
            for idx in range(1, len(barcode) + 1):
                rows = {i: [] for i in range(idx)}
                for i in range(len(barcode)):
                    rows[i % idx].append(barcode[i])
                if confirm_sets(rows):
                    return idx
            return len(barcode)

    def process_intact_barcode(barcode):
        for idx, instruction in enumerate(barcode):
            if instruction == barcode[0] and idx != 0:
                if barcode in (barcode[0:idx] * len(barcode)):
                    return len(barcode[0:idx])
        return len(barcode)

    for barcode in data:
        if '?' in barcode:
            fully_damaged = check_if_fully_damaged(barcode)
            if fully_damaged:
                total_length += 1
                continue
            else:
                total_length += process_damaged_barcode(barcode)
        else:
            total_length += process_intact_barcode(barcode)

    print(f'Part One: {total_length}')

def partTwo():
    data = open('Advent of Code Inputs/2026day4.txt').read().split('\n')
    real_barcode = ''.join(data)
    total_length = 0

    def confirm_sets(rows):
        n = len(rows)
        for i in range(len(rows)):
            items = set()
            for color in rows[i]:
                items.add(color)
            if len(items) > 2 or (len(items) == 2 and '?' not in items):
                return False
        return True

    def process_damaged_barcode(barcode):
        if (len(set(barcode)) == 1) or (len(set(barcode)) == 2 and ('?' in barcode)):
            return 1
        else:
            for idx in range(1, len(barcode) + 1):
                rows = {i: [] for i in range(idx)}
                for i in range(len(barcode)):
                    rows[i % idx].append(barcode[i])
                if confirm_sets(rows):
                    return idx
            return len(barcode)

    total_length += process_damaged_barcode(real_barcode)
    print(f'Part Two: {total_length}')


partOne()
partTwo()