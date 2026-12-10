book={"ram":4, "sita":66, "amit":99, "gita":33, "ravi":1}
print(book["gita"])


d={"name": "city"}
print(d.get("city")) #none
print(d.get("city", "unknown"))#unknown
#print(d["city"])#keyerror

d={"name":"ravi"}
d["age"]=20#add
d["name"]="ravindra"#update
print(d)

a={"x":1, "y":2}
b={"y":20, "z":30}
a.update(b)
print(a)
b.update(a)
print(b)

d={"a":1, "b":4, "c":6, "d":9}
x=d.pop("c")
del d["b"]
print(x)
print(d)


