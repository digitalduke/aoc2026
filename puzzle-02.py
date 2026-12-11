"""
Day 2: Fulminating Farmland

However, the robot's actual program is much longer. *Starting at a red waypoint, what distance would the program cause the robot to travel?*

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...

"""


waypoints = {1: "r", 2: "o", 3: "y", 4: "g", 5: "b", 6: "v"}
waypoint_legnth = len(waypoints)
programm = ""
waypoints_position = 1
distance = 0

with open("puzzle-02.input.txt", "rt") as input:
    while line := input.readline():
        programm += line.strip()

for color in programm:
    while True:
        waypoints_position += 1
        distance += 1

        if waypoints_position > waypoint_legnth:
            waypoints_position = 1

        if waypoints[waypoints_position] == color:
            break

print(distance)

#
# Part Two
#

colors_count = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}

for color in programm:
    colors_count[color] += 1

max_programm = ""

for color, count in colors_count.items():
    max_programm += color * count

waypoints_position = 1
distance = 0

for color in max_programm:
    while True:
        waypoints_position += 1
        distance += 1

        if waypoints_position > waypoint_legnth:
            waypoints_position = 1

        if waypoints[waypoints_position] == color:
            break

print(distance)
