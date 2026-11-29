def load_puzzle(example=False):
    puzzle_list = []
    file_name = "puzzle_ex.txt" if example else "puzzle.txt"
    with open(file_name, mode="rt", encoding="utf-8") as file:
        for row in file:
            puzzle_list.append(row.strip())
    return puzzle_list
            
puzzle_list = load_puzzle(example=False)

print(puzzle_list)