def check_sorted_list(lst):
    if lst==lst.sort():
        return True
    else:
        return False
    

print(check_sorted_list([1, 2, 3, 4, 5]))  