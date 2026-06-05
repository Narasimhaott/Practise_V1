from functools import reduce
list_array = [1,2,3,4,5]
def double(x):
    return x*2

new_nbr=map(double,list_array)
print(list(new_nbr))

def div_2(x):
    if x%2 ==0:
        return x

even_numbers = filter(div_2,list_array)
print(list(even_numbers))

def add_list(x,y):
    return x+y

total_sum=reduce(add_list,list_array)
print(total_sum)