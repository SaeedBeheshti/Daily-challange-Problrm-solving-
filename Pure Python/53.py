def merge_sorted_list(lst):
    list1=[1,2,3,4,5]
    list2=[6,7,8,9,10]
    extended=list1.copy()
    extended.extend(list2)
    extended.sort()
    return extended
print(merge_sorted_list([]))  # Output: [1,2,3,4,5,6,7,8,9,10]
