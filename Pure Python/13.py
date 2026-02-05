def remove_vowels(s):
    vowels = "aeiouAEIOU"
    result=''
    for i in s:
        if i not in vowels:
            result+=i
    return result

print(remove_vowels("Hello World"))