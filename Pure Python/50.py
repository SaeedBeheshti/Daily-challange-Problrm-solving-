def binary_to_decimal(str):
    decimal_value = 0
    str_length = len(str)
    for i in range(str_length):
        bit = int(str[str_length - 1 - i])
        decimal_value += bit * (2 ** i)
    return decimal_value
print(binary_to_decimal("1011"))  
