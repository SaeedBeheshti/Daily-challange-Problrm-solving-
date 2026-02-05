def remove_duplicates(lst):
    count=0
    for item in lst:
        if lst.count(item) > count:
            lst.remove(item)
    return lst

lst=[1,2,3,4,4,5,5,5,6,7,8,8,9]
print(remove_duplicates(lst))
            
