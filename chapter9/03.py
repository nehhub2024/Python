# more files

f=open("file.txt")
# lines=f.readlines()
# print(lines,type(lines))

# or

# line1=f.readline()
# print(line1,type(line1))
# line2=f.readlines()
# print(line2,type(line2))
# line3=f.readlines()
# print(line3,type(line3))

# or
line= f.readline()
while(line !=""):
    print(line)
    line=f.readline()


f.close()