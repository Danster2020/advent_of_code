def load_puzzle(example=False):
    puzzle_list = []
    file_name = "puzzle_ex.txt" if example else "puzzle.txt"
    with open(file_name, mode="rt", encoding="utf-8") as file:
        for row in file:
            puzzle_list.append(int(row.strip()))
    return puzzle_list
            
puzzle_list = load_puzzle(example=False)

dict1 = {}

for id in puzzle_list:
    dict1[id] = 0

for id in puzzle_list:
    dict1[id] += 1
    
sorted_dict1 = dict(sorted(dict1.items(), key=lambda item: item[1]))

top = list(sorted_dict1)[-3:]
total = 1
for val in top:
    total *= val
    
print(total)
