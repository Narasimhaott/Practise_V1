list_array =[1,2,3,"Kishore"]
# print (sum(list_array))

# def sum_kishore(a,b):
#     print(a+b)
# print("enter your first number")
# a=int(input())
# print("enter your second number")
# b=int(input())
# sum_kishore(a,b)

dict_array = {"User1":{"Username":"kishore", "location":"USA"}, "User2":{"Username":"Swetha","location":"India"}}
# print (dict_array)
# dict_array = [{"Username":"kishore", "location":"USA"}, {"Username":"Swetha","location":"India"}]
# print (dict_array["User2"])
dict_array["User2"]["location"] = "Canada"
# print (dict_array["User2"]["location"])
for key,value in dict_array.items():
    # print(key)
    # print(value)
    for i,j in value.items():
        print(i)
        print(j)
