color_position = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def solve():
    distance_traveled = 0
    with open("inputfile") as inputfile:
        instruction = inputfile.readline()
        position = 0
        for waypoint in instruction:
            next_position = color_position[waypoint]
            distance_traveled += next_position - position
            if next_position <= position:
                distance_traveled += 6
            position = next_position
    print(distance_traveled)

if __name__ == '__main__':
    solve()