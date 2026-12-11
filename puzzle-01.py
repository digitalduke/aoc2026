"""
Day 1: Dusty Shed

Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?

Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?
"""

from collections import defaultdict

ids = defaultdict(int)

with open("puzzle-01.input.txt", "rt") as input:
    for item in input:
        number = int(item.strip())
        ids[number] += 1

sorted_dict = sorted(ids.items(), key=lambda item: item[1], reverse=True)
max_ids = dict(sorted_dict[:3])
min_ids = dict(sorted_dict[-3:])

output = 1
for key in max_ids:
    output *= key

print(output)

output = 1
for key in min_ids:
    output *= key

print(output)
