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
     