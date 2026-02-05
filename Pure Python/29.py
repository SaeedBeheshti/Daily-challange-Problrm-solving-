def find_longest_word(str):
    words=str.split()
    longest_word=""
    for word in words:
        if len(words) > len(longest_word):
            longest_word = word
    return longest_word


print(find_longest_word("The quick brown fox jumped over the lazy dog"))