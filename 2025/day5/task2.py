import re

ranges = []

with open("puzzle.txt", encoding="utf-8") as file:
    checking_ranges = True
    for row in file:
        if len(row) == 1:
            checking_ranges = False
            continue
        if checking_ranges:
            regex = re.findall("\\d+", row)
            ranges.append((int(regex[0]), int(regex[1])))
        else:
            break

ranges = tuple(sorted(ranges))
updated_ranges = []
# updated_ranges.append(ranges[0]) # add first range
# print(ranges)

nr_of_fresh = 0

for rang in ranges:
    added_range = False
    start = rang[0]
    end = rang[1]
    
    for i, u_rang in enumerate(updated_ranges):
        u_start = u_rang[0]
        u_end = u_rang[1]
        # print(u_start, u_end)
        # print("start", start)
        
        if start >= u_start and start <= u_end:
            new_start = u_end + 1
            if new_start > end:
                added_range = True
                break
            else:
                updated_ranges.append((new_start, end))
                added_range = True
    if not added_range:
        updated_ranges.append((start, end))

print(ranges)
print(updated_ranges)

def get_fresh_ids(range: tuple):
    # print(range[1] - range[0] + 1)
    return range[1] - range[0] + 1

for rang in updated_ranges:
    nr_of_fresh += get_fresh_ids(rang)

print(nr_of_fresh)

