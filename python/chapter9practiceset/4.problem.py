word="Donkey"

with open("chapter9practiceset/file.txt", "r")as f:
    content=f.read()

contentNew =content.replace(word, "######")

with open("chapter9practiceset/file.txt", "w")as f:
    f.write(contentNew)


