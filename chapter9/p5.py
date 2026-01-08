words=["donkey","gande","chor"]
with open("p5F.txt","r") as f:
    content=f.read()
    
    for word in words:
        
         content  = content.replace(word,"#"*len(word))

with open ("p5F.txt","w") as f:
    f.write(content) 
    