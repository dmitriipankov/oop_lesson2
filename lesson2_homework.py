with open('recipes.txt', encoding='utf-8') as f:
    # print(f.readline().strip())
    # print(f.readline().strip())
    # print(f.readline().strip())
    # print(f.readline().strip())
    # print(f.readline().strip())
    # print(f.readline() == '\n')
    # print(f.readline() is None)
    # lines = f.readlines()
    # print(type(lines))
    # print(len(lines))
    # print(lines)

    for line in f:
        print(line.strip())
        if line == '\n':
            continue