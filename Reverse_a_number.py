num=int(input("Enter a integer:"))
temp=abs(num)
reverse_num=0

while temp>0:
    digit=temp%10
    reverse_num=reverse_num*10+digit
    temp//=10

print("Reverse number:",reverse_num)