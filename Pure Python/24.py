def check_perdect_square(num):
    if num >0 and (num**0.5).is_integer():
        return True
    else:
        return False
    
print(check_perdect_square(144)) 
        