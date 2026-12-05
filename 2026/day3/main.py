def part1():
    with open("input.txt", "r") as file:
        array = [list(line.rstrip()) for line in file.readlines()]

    tree_count = 0

    for row_index, line in enumerate(array):
        for column_index, char in enumerate(line):
            if char == "#":
                left_tree = column_index
                for k in range(column_index+1, len(line)):
                    if line[k] == "#":
                        distance = k - left_tree
                        if row_index + distance < len(array) and array[row_index + distance][left_tree] == "#" and array[row_index + distance][
                            k] == "#":
                            tree_count += 1

    print(tree_count)

def part2():
    with open("input.txt", "r") as file:
        array = [list(line.rstrip()) for line in file.readlines()]

    tree_count = 0

    for row_index, line in enumerate(array):
        for column_index, char in enumerate(line):
            if char == "#":
                left_tree_row = row_index
                left_tree_column = column_index
                for seek_column in range(column_index+1, len(line)):
                    if line[seek_column] == "#":
                        distance = seek_column - left_tree_column
                        if row_index + distance < len(array) and array[row_index + distance][left_tree_column] == "#" and array[row_index + distance][
                            seek_column] == "#":
                            tree_count += 1

                    for seek_row in range(seek_column+1, len(array)):
                        if array[seek_column][seek_row] == "#":
                            row_distance = seek_row - left_tree_row
                            column_distance = seek_column - left_tree_column
                            if seek_row + row_distance < len(array) and seek_column + column_distance < len(line) and array[row_index + row_distance][left_tree_column + column_distance] == "#" and array[row_index + row_distance][
                                seek_column + column_distance] == "#":
                                tree_count += 1

    print(tree_count)


if __name__ == "__main__":
    part1()
    part2()