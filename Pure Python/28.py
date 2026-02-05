def sum_of_even_numbers(lst):
    list=[]
    sum=0
    for item in lst:
        if item.isdigit() and int(item) % 2 != 0:
            list.append(int(item))   
    for i in list:
        sum+=i
    return sum

print(sum_of_even_numbers(['1', '2', '3', '4', '5', '6']))
