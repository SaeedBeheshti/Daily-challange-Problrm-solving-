def check_perfect_cube(n):
    if n<0:
        return False
    if n**1/3== round(n**1/3):
        return True
    else:
        return False
print(check_perfect_cube(16)) 
    