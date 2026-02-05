def sum_even_digits(x):
    count=0
    for digit in str(x):
        if int(digit) % 2 == 0:
            count+=int(digit)
    return count
print(sum_even_digits(123456))  