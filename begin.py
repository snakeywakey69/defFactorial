num=int(input("what is your number"))
def factorial(num):
    start=num
    while (num>1):
        num-=1
        start=start*num
    print(start)
factorial(num)