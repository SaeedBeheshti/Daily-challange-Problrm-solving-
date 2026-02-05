def range_of_list(lst):
        if len(lst)==0:
            return ValueError
        max_value=lst[0]
        min_value=lst[0]
        for item in lst:
                     if item > max_value:
                        max_value= item
                        if item < min_value:
                            min_value=item
        return[min_value,max_value]
print(range_of_list([1,2,3,4,5]))

    

    
