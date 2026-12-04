from functools import reduce

nums=[1,2,3,4,5,6,7,8,9,10]
#def is_even(n):
 #   return n%2==0

#is_even = lambda n: n%2==0

even=list(filter(lambda n:n%2==0, nums))

print(even)

#def double_it(n):
 #   return n*2

double=list(map(lambda n:n*2, even))

print(double)

#def add(a,b):
 #   return a+b

sum=reduce(lambda a,b:a+b, double)
print(sum)