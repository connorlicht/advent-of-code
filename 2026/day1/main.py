def main():
    count = {}

    with open("input.txt", "r") as file:
        lines = file.readlines()

    for line in lines:
        count[line.strip()] = count.get(line.strip(), 0) + 1

    sorted_values = sorted(count, key=lambda k: count[k], reverse=True)
    contraptions = int(sorted_values[0]) * int(sorted_values[1]) * int(sorted_values[2])
    print(contraptions)

    sorted_values = sorted(count, key=lambda k: count[k])
    thingimabobs = int(sorted_values[0]) * int(sorted_values[1]) * int(sorted_values[2])
    print(thingimabobs)

if __name__ == '__main__':
    main()