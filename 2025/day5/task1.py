import re

ranges = []
ids = []

with open("puzzle.txt", encoding="utf-8") as file:
    checking_ranges = True
    for row in file:
        if len(row) == 1:
            checking_ranges = False
            continue
        if checking_ranges:
            regex = re.findall("\d+", row)
            ranges.append((int(regex[0]), int(regex[1])))
        else:
            ids.append(int(row))

ranges = tuple(ranges)
ids = tuple(ids)

nr_of_fresh = 0

def is_spoiled(ranges: tuple, id: int):
    for range in ranges:
        if id >= range[0] and id <= range[1]:
            return False
    return True

for id in ids:
    if not is_spoiled(ranges, id):
        nr_of_fresh += 1
        
print(nr_of_fresh)