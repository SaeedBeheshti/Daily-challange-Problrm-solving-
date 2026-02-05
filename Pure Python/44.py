def check_unique(lst):
    if len(lst) == len(set(lst)):
        return True
    else:
        return False
print(check_unique([1, 2, 3, 4])) 