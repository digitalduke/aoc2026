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
