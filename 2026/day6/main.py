from math import sqrt

def part1():
    with open("input.txt", "r") as file:
        lines = file.readlines()

    result_dict = {}

    for line in lines:
        num, csv_line = line.strip().split("-")
        csv_line = set(csv_line.split(","))

        result_dict.setdefault(num, set()).update(csv_line)
        for value in csv_line:
            result_dict.setdefault(value, set()).add(num)

    result_dict = dict(sorted(result_dict.items(), key=lambda item: len(item[1]), reverse=True))

    result = build_grid(result_dict)
    mid_index = len(result) // 2
    print(result[mid_index][mid_index])

def build_grid(result_dict):
    length = int(sqrt(len(result_dict)))
    array = [[0] * length for _ in range(length)]
    plotted = set()

    first_value = next(key for key, value in result_dict.items() if len(value) == 2)
    array[0][0] = first_value
    plotted.add(first_value)

    for j in range(1, length):
        for candidate in result_dict[array[0][j - 1]]:
            if candidate not in plotted and (len(result_dict[candidate]) == 2 or len(result_dict[candidate]) == 3):
                array[0][j] = candidate
                plotted.add(candidate)
                break

    for i in range(1, length):
        for candidate in result_dict[array[i - 1][0]]:
            if candidate not in plotted and (len(result_dict[candidate]) == 2 or len(result_dict[candidate]) == 3):
                array[i][0] = candidate
                plotted.add(candidate)
                break

        for j in range(1, length):
            top = result_dict[array[i - 1][j]]
            left = result_dict[array[i][j - 1]]
            for candidate in top.intersection(left):
                if candidate not in plotted:
                    array[i][j] = candidate
                    plotted.add(candidate)
                    break

    return array

if __name__ == "__main__":
    part1()