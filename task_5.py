def main() -> None:
    '''Counts the total number of descendants for a given person in a family tree.'''
    n = int(input())
    children = {}

    for i in range(n):
        parent, child = input().split()
        children.setdefault(parent, []).append(child)

    name = input()

    def count_descendants(person):
        total = 0
        if person in children:
            for child in children[person]:
                total += 1 + count_descendants(child)
        return total

    result = count_descendants(name)
    print(result)


if __name__ == '__main__':
    main()