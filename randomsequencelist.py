import random
family= ["karimulla","Rubina","azeez shaik","Arshad"]
family.extend(["ha" , "ba"])
print(family)
print(random.choice(family))
family_h = random.randint( 0, 5 )
print(family[family_h])
