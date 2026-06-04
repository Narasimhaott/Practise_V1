fruits = ["apple","apple","apple","banana","pineapple","banana","apple","orange"]
dict_fruit = {}
for fruit in fruits:
    if fruit in dict_fruit:
        dict_fruit[fruit] =1
    else:
        dict_fruit[fruit]+=1
print(dict_fruit)