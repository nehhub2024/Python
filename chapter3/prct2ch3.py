# letter = '''Dear <|Name|>,
#             You are selected !
#             <|Date|>'''
            
#             # print(letter.replace("<|Name|>","Neha").replace("<|Date|>","30th march 2005"))
#     print(letter.replace("<|Name|>","Neha").replace("<|Date|>","30 march 2005"))

letter = '''Dear <|Name|>,
You are selected!
<|Date|>'''

print(letter.replace("<|Name|>", "Neha").replace("<|Date|>", "30 March 2005"))
