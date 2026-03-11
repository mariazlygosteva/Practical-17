def main() -> None:
    '''
    Reads antonym pairs and prints the antonym of a given word.

    The program first reads an integer n, then reads n lines each containing two words
    that are antonyms. It stores them in a dictionary. Then it reads a single word
    and prints its antonym if found, otherwise prints the word itself.
    '''
    n = int(input('Enter a string: '))
    antonyms = {}

    for i in range(n):
        a, b = input().split()
        antonyms[a] = b
        antonyms[b] = a

    word = input()
    print(antonyms.get(word, word))


if __name__ == '__main__':
    main()