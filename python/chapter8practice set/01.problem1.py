def greatest(a, b, c):
    if(a>b and b>c):
        return a
    elif(b>c and b>a):
        return b
    elif(c>b and c>a):
        return c
    

a=10
b=20
c=30
print(greatest(a, b,c))
