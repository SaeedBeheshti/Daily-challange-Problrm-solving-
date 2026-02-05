def check_multiple(x):
    sum=0
    for i in x:
        if len(x+1)==5 or len(x+1)==0:
            print('This number is multiple of five')
        else:
            for i in x:
                sum+=i
                if sum%3==0:
                    print('This number is multiple of three')
                return x
print(check_multiple(10))
                