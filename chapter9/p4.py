word="donkey"
with open("p4F.txt","r") as f:
    content=f.read()
contentNew  = content.replace(word,"######")

with open ("p4F.txt","w") as f:
    f.write(contentNew) 
    