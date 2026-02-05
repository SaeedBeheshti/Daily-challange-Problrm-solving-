def count_digits(str):
    count=0
    for char in str:
        if char.isdigit():
            count+=1
    return count

print(count_digits("Hello123"))  