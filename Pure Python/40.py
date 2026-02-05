def product_of_list(lst):
    product=1
    for item in lst:
        product*=item
    return product
print(product_of_list([1,2,4]))
