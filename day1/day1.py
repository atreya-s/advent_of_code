
def load_numbers(filename):
    numbers = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if clean_line:  
                numbers.append(float(clean_line))
    return numbers

"""
Can use Counter but manual implementation with dict
def three_most_common(numbers):
    from collections import Counter
    count = Counter(numbers)
    return count.most_common(3)
"""

def three_most_common(numbers):
    frequencies = {}
    for number in numbers:
        frequencies[number] = frequencies.get(number, 0) + 1

    ranked = sorted(
        frequencies.items(),
        key=lambda pair: pair[1],
        reverse=True,
    )
    return ranked[:3]


my_numbers = load_numbers("/Users/atreyasridharan/miniforge3/bin/advent_of_code/day1/aoc_input_day1.txt")
three_common_numbers = three_most_common(my_numbers)
multiplication_result = three_common_numbers[0][0] * three_common_numbers[1][0] * three_common_numbers[2][0]
print(three_common_numbers)
print(multiplication_result) #Answer in int form not float lol


