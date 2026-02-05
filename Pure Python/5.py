def check_sign(x):
    if x > 0:
        return "Positive"
    elif x < 0:
        return "Negative"
    else:
        return "Zero"
print(check_sign(10))
print(check_sign(-5))   
print(check_sign(0))    