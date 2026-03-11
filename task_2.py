def main() -> None:
    '''
    Reads a number N, then N pairs of Russian-English words,
    then a phrase to translate. Outputs the translated phrase.
    '''
    n_line = input('Enter a string: ').strip()
    n = int(n_line.split()[0]) if n_line else 0
    dictionary = {}

    for i in range(n):
        russian, english = input().split()
        dictionary[russian] = english

    phrase = input()
    words = phrase.split()
    translated = [dictionary.get(word, word) for word in words]
    print(' '.join(translated))


if __name__ == '__main__':
    main()