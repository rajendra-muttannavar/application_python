'''def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
    
result=fact(5) 
print(result)  '''

'''def fact(num):
    res=1
    for i in range(1, num+1):
        res*=i
    return res

result=fact(5)
print(result)  '''

def fact(num):
     if num==1:
          return 1
     
     return num*fact(num-1)

result=fact(5)
print(result)