#1
a=[1,2,3,4,5,6,7,8,9]
b=int(input("Enter the target:"))
for i in a:
    if i==b:
        print("Found:",b)
        break
    else:
        print("Not Found")
#2(Checking for Prime Numbers)
n=int(input("Enter number"))
for i in range(2,n):
    if n%i==0:
        print(n,"is not Found")
        break
    else:
        print(n,"is prime")
