def intersection_of_lists(list1, list2):
    return [item for item in list1 if item in list2]
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
result = intersection_of_lists(list1, list2)
print("Intersection:", result)  