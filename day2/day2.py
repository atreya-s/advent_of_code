

def load_string(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return ''.join(line.strip() for line in file)


def calculate_distance(path):
    key = 'roygbv'

    curr = 'r'
    count = 0

    for c in path:
        count += ( (key.index(c) - key.index(curr))%6 or 6)
        curr = c
    return count

path = load_string("/Users/atreyasridharan/miniforge3/bin/advent_of_code/day2/aoc_input_day2.txt")
print(calculate_distance(path))


sorted_key = 'oygbvr'
max_dist = ''.join(sorted(path, key=sorted_key.index, reverse=True))

print(calculate_distance(max_dist))