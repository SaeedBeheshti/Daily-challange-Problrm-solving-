def check_numeric_palindrome(x):
    if x == x[::-1]:
        return True
    else:
        return False
print(check_numeric_palindrome("122")) 

