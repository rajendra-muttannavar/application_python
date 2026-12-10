book={"ram":4, "sita":66, "amit":99, "gita":33, "ravi":1}
print(book["gita"])


d={"name": "city"}
print(d.get("city")) #none
print(d.get("city", "unknown"))#unknown
print(d["city"])#keyerror

d={"name":"ravi"}
d["age"]=20#add
d["name"]="ravindra"#update
print(d)