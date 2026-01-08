dict1 = {'a': 10, 'b': 20}
dict2 = {'a': 5, 'b': 15}

merged = {}

for key in dict1:
    merged[key] = dict1[key] + dict2.get(key, 0)

print(merged)
