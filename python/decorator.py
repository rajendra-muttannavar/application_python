
def greater_first(func):
    def wrap(a,b):
        if a<b:
            a,b =b, a
        return func(a, b)
    return wrap   
     
@greater_first
def sub(a, b):
    return a-b
      
@greater_first
def div(a, b):
    return a/b
      
      
result1=sub(2, 4)
print(result1)

result2=div(2, 4)
print(result2)

