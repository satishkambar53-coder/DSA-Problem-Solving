num=int(input("Enter number:"))

if num<0:
    print("Factorial is not defined a negative number")

else:
    factorial=1

    for i in range(1,num+1):
        factorial=factorial*i

    print("Factorial=",factorial)