def list_sum(lst):
    su = 0
    for item in lst:
        if item.isdigit():
            su += int(item)
    return su
u = ['1', '2', '3', '4', '5']     
print(list_sum(u))
