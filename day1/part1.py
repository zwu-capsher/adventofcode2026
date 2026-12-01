# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def solve():
    histogram = {}
    with open("inputfile") as inputfile:
        for line in inputfile:
            num = int(line)
            if num in histogram:
                histogram[num] = histogram[num] + 1
            else:
                histogram[num] = 1

    largest3 = sorted(histogram.items(), key=lambda item: item[1], reverse=True)[:3]
    smallest3 = sorted(histogram.items(), key=lambda item: item[1])[:3]

    product = 1
    for key, value in largest3:
        product *= key

    print("Part 1:")
    print(product)

    product = 1
    for key, value in smallest3:
        product *= key

    print("Part 2:")
    print(product)
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    solve()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
