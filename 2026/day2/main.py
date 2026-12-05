def main():
    with open('input.txt') as file:
        program = list(file.readline().strip())

    print(count(program))
    program = sorted(program, key=optimal_order)
    print(count(program))

def optimal_order(char):
    if char == 'r':
        return 0
    elif char == 'v':
        return 1
    elif char == 'b':
        return 2
    elif char == 'g':
        return 3
    elif char == 'y':
        return 4
    elif char == 'o':
        return 5
    return None

def count(line):
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

    num_steps = 0
    for char in line:
        num_steps += 1
        index = num_steps % 6
        while char != waypoints[index]:
            num_steps += 1
            index = num_steps % 6
    return num_steps


if __name__ == '__main__':
    main()