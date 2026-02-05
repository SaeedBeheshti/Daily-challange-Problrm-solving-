def count_capitals(str):
    count_capitals = 0
    for cahr in str:
        if cahr.isupper():
            count_capitals += 1
    return count_capitals

print(count_capitals("Hello World!"))  
