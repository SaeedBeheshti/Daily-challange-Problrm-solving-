def remove_duplicates(lst):
    for item in lst:
        if lst.count(item) > 1:
            lst.remove(item)
    return lst
print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))  