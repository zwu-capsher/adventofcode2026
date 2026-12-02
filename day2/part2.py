histogram = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0,
}
optimal_order = ['r', 'v', 'b', 'g', 'y', 'o']
def solve():
    distance_traveled = 0
    with open("inputfile") as inputfile:
        instruction = inputfile.readline()
        for waypoint in instruction:
            histogram[waypoint] += 1

    gap = 0
    for color in optimal_order:
        if histogram[color] != 0:
            distance_traveled += histogram[color] * 6
            distance_traveled -= gap
            gap = 1
        else:
            gap += 1

    print(distance_traveled)

if __name__ == '__main__':
    solve()