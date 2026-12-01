# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def solve():
    # Welcome to your Python project!
    histogram = {}
    with open("inputfile") as inputfile:
        for line in inputfile:
            num = int(line)
            if num in histogram:
                histogram[num] = histogram[num] + 1
            else:
                histogram[num] = 1

    largest = sorted(histogram.items(), key=lambda item: item[1], reverse=True)[:3]
    smallest = sorted(histogram.items(), key=lambda item: item[1])[:3]
    print(largest)

    product = 1
    for key, value in largest:
        product *= key

    print(product)

    product = 1
    for key, value in smallest:
        product *= key

    print(product)
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    solve()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
