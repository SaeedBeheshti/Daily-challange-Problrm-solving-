def list_gir(lst):
    average = sum(lst) / len(lst)
    for item in lst:
        if not isinstance(item, (float, int)):
            return "List should contain only numbers"
        if len(lst)<1:
            return "List should contain at least one number"
        return average
    
print(list_gir([1, 2, 3, 4, 5]))  
    