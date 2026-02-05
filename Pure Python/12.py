def count_lowercase(s):
    count=0
    for i in range(len(s)):
        if s[i].lower()==s[i]and s[i].isalpha():
            count+=1
    return count
print(count_lowercase("Hello World!"))  