# def add(a,b):
#     print(a+b)
# add(1,2)


# add_lambda =lambda x,y: x+y
# print(add_lambda(5,10))

# Write a Python program to sort tuples using Lambda.

tuple1 = (100, 800, 600, 400, 900)
c=list(tuple1)
x=sorted(c,key=lambda a:a) 
print(x)

# Write a Python program to square and cube every number in a given list of integers using Lambda
num=(2,4,6,8,10,12)
square= list(map(lambda x:x**2,num))
print(square)

cube=list (map(lambda x:x**3,num))
print(cube)

# Write a Python program to count the even and odd numbers in a given array of integers using Lambda.
num = [1,2,3,4,6,8,10]

even_num= list(filter(lambda x: x%2 == 0, num))
print(even_num)

odd_numb = list(filter(lambda x: x%2 != 0, num))
print(odd_num)


# Write a Python program to add two given lists using map and lambda.
list1 = [1,2,3]
list2 = [4,5,6]

list_map = list(map(lambda x,y: x+y, list1,list2))
print(list_map)