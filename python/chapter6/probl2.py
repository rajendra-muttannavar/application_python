m1=int(input("enter marks of m1: "))
m2=int(input("enter marks of m2: "))
m3=int(input("enter marks of m3: "))

total_percentage=(100*(m1+m2+m3))/300

if(total_percentage>40 and m1>33 and m2>33 and m3>33):
    print("you'r are passed: ", total_percentage)

else:
    print("try next time:", total_percentage)    
