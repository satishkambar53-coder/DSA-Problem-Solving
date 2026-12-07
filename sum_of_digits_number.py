num=int(input("Enter an integer:"))
temp=abs(num) #convert negative  into positive magnitude
total=0

while temp>0:
    digit=temp%10  #gets last digits
    temp+=digit
    temp//=10 #remove the final digit

print("sum of digit:",total)