a = [10, 30, 3, 48, 28, 69, 99]

largest=float('-inf')
secondlarg=float('-inf')

for i in a:
    if i>largest:
        secondlarg=largest
        largest=i
    elif i>secondlarg and i!=largest:
        secondlarg=i

if secondlarg==float('-inf'):
    print("There is no second largest element.")
else:
    print("The second largest element is:", secondlarg)        
