p1="make a lot of money"
p2="buy now"
p3="amazing building"
p4="i am rich"

message=input("enter a comment: ")

if((p1 in message) or (p2 in message) or (p3 in message) or (p4 in message)):
    print("this comment is spam")

else:
    print("this comment is not spam")     

