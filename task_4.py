def main() -> None:
    '''Reads shape assignments and prints the shape of a given object.'''
    n = int(input())
    form_dict = {}

    for i in range(n):
        parts = input().split()
        form = parts[0]
        for item in parts[1:]:
            form_dict[item] = form

    word = input()
    print(form_dict.get(word, word))


if __name__ == '__main__':
    main()