for num in range(1,31):
    if num % 3 == 0 and num% 5== 0:
        print("FIZZBUZZ",end="\t")
    elif num%3==0:
        print("FIZZ",end="\t")
    elif num%5==0:
        print("BUZZ",end="\n")
    else:
        print(num,end="\n")
