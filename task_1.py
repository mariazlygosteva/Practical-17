def main() -> None:
    '''
    Read a string from user, count word frequencies,
    and output unique words sorted by frequency (most frequent first).
    Words with equal frequency retain their original order of first appearance.
    '''
    s = input('Enter a string: ')
    words = s.split()
    freq = {}
    unique_words = []

    for w in words:
        if w not in freq:
            freq[w] = 0
            unique_words.append(w)
        freq[w] += 1

    unique_words.sort(key=freq.get, reverse=True)
    print(' '.join(unique_words))


if __name__ == '__main__':
    main()