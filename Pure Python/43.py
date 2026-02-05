def remove_first_occurrence(lst, value):
    try:
        lst.remove(value)
    except ValueError:
        pass
    return lst

print(remove_first_occurrence([1, 2, 3, 2, 4], 2))   