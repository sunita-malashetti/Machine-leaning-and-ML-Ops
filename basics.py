print("helo world")
a=5
b=int(input())
print(b) 
print(type(a))
name="sunita"
print(type(name))
c=7.5
print(type(c))

x=1
y=2.5
z="python"
x,y,z=1,2.5,"python"
print(x,y,z)

n=int(input("Enter a number: "))
while n!=1:
    
    if n%2==0:
        n=n//2
    else:
        n=3*n+1
        print(n)

def add(a,b):
    return a+b

sum=add(5,6)
print(sum)

from operator import sub


def add(a,b):
    return a-b
sum=sub(5,6)
print(sum)

n=int(input("Enter a number: "))
temp=n
sum=0
while temp>0:
    digit=temp%10
    fact=1
    for i in range(1,digit+1):
        fact=fact*i
    sum=sum+fact
    temp=temp//10
if sum==n:
    print("is a strong number")
else:
    print("is not a strong number")

a=[10,20,30,40,50]
print(a)
a= [10,20,30,40,50]
print(a[0])
print(a[1])

a= [10,20,30,40,50]
print(a[-1])
print(a[-2])

a=[10,20,30,40,50]
print(a[1:4])



a=[10,20,30,40,50]
a.append(60)
a.insert(2,25)
print(a)

a= [10,20,30,40,50]
a.remove(30)
print(a)


a= [10,20,30,40,50]
a.pop(2)
print(a)

a= [10,20,30,40,50]
print(len(a))

student={
    "name":"sunita",
    "age":20,
}
print(student["name"])


