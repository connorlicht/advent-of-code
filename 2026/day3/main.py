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

    for left_tree_row in range(len(array)):
        for left_tree_column in range(len(array[left_tree_row])):
            if array[left_tree_row][left_tree_column] == "#":
                for right_tree_row in range(left_tree_row, len(array)):
                    row_distance = right_tree_row - left_tree_row
                    for right_tree_column in range(left_tree_column+1, len(array[left_tree_row])):
                        if array[right_tree_row][right_tree_column] == "#":
                            column_distance = right_tree_column - left_tree_column
                            if (right_tree_row + column_distance < len(array)
                                    and right_tree_column - row_distance >= 0
                                    and left_tree_row + column_distance < len(array[right_tree_row])
                                    and left_tree_column - row_distance >= 0
                                    and array[left_tree_row + column_distance][left_tree_column - row_distance] == "#"
                                    and array[right_tree_row + column_distance][right_tree_column - row_distance] == "#"):

                                tree_count += 1

    print(tree_count)

if __name__ == "__main__":
    part1()
    part2()