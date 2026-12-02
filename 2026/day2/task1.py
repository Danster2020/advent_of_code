def load_puzzle(example=False):
    puzzle_list = []
    file_name = "puzzle_ex.txt" if example else "puzzle.txt"
    with open(file_name, mode="rt", encoding="utf-8") as file:
        for row in file:
            for col in row:
                puzzle_list.append(col.strip())
    return puzzle_list
            
puzzle_list = load_puzzle(example=False)

my_map = "roygbv"
distance = 0
curr_index = 0
curr_pos = "r"
prev_waypoint = None

for waypoint in puzzle_list:
    
    if prev_waypoint is not None and prev_waypoint == waypoint:
        distance += 6
        continue

    while curr_pos != waypoint:
        distance += 1
        curr_index += 1
        curr_pos = my_map[(curr_index) % 6]
    prev_waypoint = waypoint
    
print(distance)