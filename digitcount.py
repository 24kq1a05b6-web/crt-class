n=int(input("Enter a number:"))
s=0
temp=n
while(n):
    r=n%10
    s=s*10+r
    n=n//10
if s==temp:
    print("p")
