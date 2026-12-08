guest=["ravi","sachin","rahul","sachin","ravi"]
unique=[]
duplicate_count=0
for x in guest:
    if x not in unique:
        unique.append(x)
    else:
        duplicate_count+=1

print(unique)
print(duplicate_count)        
     

s={1, 2, 3}  

print(s)
s.add(4)
print(s)
s.add(2)
s.update({5, 6, 6})
print(s)
s.discard(8)
print(s)
s.discard(2)
print(s)
s.remove(8)
print(s)
s.remove(2)
print(s)   