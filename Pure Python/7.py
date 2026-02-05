def count_vowels(str):
    count=0
    for i in range(len(str)):
        if str[i] in 'aeiouAEIOU':
            count=count+1
    return count
print(count_vowels("Hello World"))  