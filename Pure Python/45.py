def find_minimum(lst):
    min=0
    for i in lst:
        if i<min:
            min=i
    return min
print(find_minimum([3,1,4,1,5,9,-3,6]))