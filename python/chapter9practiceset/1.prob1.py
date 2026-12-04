f=open("chapter9practiceset/poem.txt")
content=f.read()
if("twinkle"  in content):
    print("word twinkle is present in the content")

else:
   print("twinkle is not present in content")

f.close()