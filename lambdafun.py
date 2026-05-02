def add(x,y):
    return x+y

result=add(4,6);
print(result);

# hoew to write lambda
add_lambda=lambda x,y:x+y
print(add_lambda(2,3))

# Write a Python program to sort tuples using Lambda.
tuple1 = (100, 800, 600, 400, 900)
c=list(tuple1)
x=sorted(c,key=lambda a:a) #values will be stored in key
print(x)

#Exercise SORT Tuple
# tuple7=(100,800,600,300,900)
# c=list(tuple7)
# print(c)
# c.sort()
# print(c)
# d=tuple(c)
# print(d)

# Write a Python program to square and cube every number in a given list of integers using Lambda
numbers = [1, 2, 3, 4, 5]
square_list = []
 for i in numbers:
  square_list.append(i**2)
 print("Square List:", square_list)

##Turn Every Item into Square
# numbers = [1, 2, 3, 4, 5]
# square_list = []
# for i in numbers:
#  square_list.append(i**2)
# print("Square List:", square_list)

# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
# Write a Python program to add two given lists using map and lambda.
#Write a Python program to sort tuples using Lambda.
tuple7  = (6,5,66,2.2)
tuple_list = list(tuple7)
sort_tuple = sorted(tuple_list, key=lambda x: x)
print(sort_tuple)

#Write a Python program to square and cube every number in a given list of integers using Lambda
number = [2,4,6,8,10]

#square = [number, lambda x: x**2]
square = list(map(lambda x: x**2, number))
print(square)
cube  = list(map(lambda x: x**3, number))
print(cube)

#Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
number = [1,2,3,4,6,8,10]
even_number = list(filter(lambda x: x%2 == 0, number))
print(even_number)
odd_number = list(filter(lambda x: x%2 != 0, number))
print(odd_number)


#Write a Python program to add two given lists using map and lambda.
list1 = [1,2,3]
list2 = [4,5,6]

list_map = list(map(lambda x,y: x+y, list1,list2))
print(list_map)