# Dic and set
marks={
"Harry":100,
"Neha":80,
"Rohan":90
}
print(marks,type(marks))
print(marks.keys())
print(marks.items())
print(marks.values())


# update
marks.update({"Harry":99,"Renuka":1000})
print(marks)

marks.pop("Harry")
print(marks)