from collections import Counter

def partOne():
    data = open('Advent of Code Inputs/2026day4TEST.txt').read().split('\n')
    total_length = 0

    def check_if_fully_damaged(barcode):
        colors = 'roygbv'
        for instruction in barcode:
            if instruction in colors:
                return False
        return True

    def process_damaged_barcode(barcode):
        if (len(set(barcode)) == 1) or (len(set(barcode)) == 2 and ('?' in barcode)):
            return 1
        else:
            # Sort the list, 0 / half length, 1 half length + 1, 
            for idx in range(1, len(barcode) + 1):
                rows_to_check = []
                    
                #rows = [[barcode[0]], [barcode[half-length],], [barcode[1], barcode[half-length + 1]]]
                rows = [barcode[x: len(barcode) // idx] for x in range(0, len(barcode), len(barcode) // idx)]
                print(rows)
                row_list = list()
                for row in rows:
                    row_list.append(row)
                    if (len(set(row)) == 1) or (len(set(row)) == 2 and ('?' in row)):
                        print(barcode, row_list, idx + 1)
                        return idx + 1
                    
        print(barcode)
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
                print(barcode, 'fully damaged', 1)
                continue
            else:
                total_length += process_damaged_barcode(barcode)
        else:
            total_length += process_intact_barcode(barcode)

    print(f'Part One: {total_length}')

def partTwo():
    data = open('Advent of Code Inputs/2026day3.txt').read().split('\n')


partOne()
partTwo()