def count_substring(s, sub):
    count = start = 0
    while True:
        start = s.find(sub, start)
        if start == -1:
            break
        count += 1
        start += len(sub)
    return count

print(count_substring("ababa", "aba"))  
print(count_substring("aaaa", "aa"))    
