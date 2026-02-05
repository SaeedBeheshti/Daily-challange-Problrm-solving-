def largest_even(lst):
    max_even = None
    for num in lst:
        if num % 2 == 0:
            if max_even is None or num > max_even:
                max_even = num
    return max_even

print(largest_even([1, 3,4,8, 5, 7])) 