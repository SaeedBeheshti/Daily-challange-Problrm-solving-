def power_of_two(x):
    if x >=1 and (x & (x - 1)) == 0:
        return True
    else:
        return False
    
print(power_of_two(15))