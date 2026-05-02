#Create a Tuple: Create a tuple named my_tuple containing the numbers 1, 2, 3, 4, and 5.
#Access Elements: Access and print the third element of my_tuple.
#Tuple Length: Find and print the length of my_tuple.
my_tuple=(1,2,3,4,5)
#Exercise 1: Perform Basic Tuple Operations
print(my_tuple[2])
print(my_tuple.count)
print(len(my_tuple))
#Exercise 2: Tuple Repetition
print(my_tuple*3)
#Exercise 3: Slicing Tuples
print(my_tuple[1:4])
#Exercise 4: Reverse the tuple
print(my_tuple[::-1])
#Exercise 5: Access Nested Tuples
tuple1=("Orange",[10,20,30],[5,15,25])
print(tuple1[2][1])

#Exercise 6: Create a tuple with single item 50
tuple2=(50,)

#Exercise 7: Unpack the tuple into 4 variables
tuple3=(1,True,False,20)
a,b,c,d=tuple3
print(a)
print(b)
print(c)
print(d)

#Exercise 8: Swap two tuples in Python
tuple4=(10,20,30,40)
tuple5=(50,60,70,80)
tuple4,tuple5=tuple5,tuple4
print(tuple4)
print(tuple5)

#Exercise 9: Copy Specific Elements From Tuple
tuple6=(100,200,True,"Shweta")
a=tuple6[1]
print(a)

#Exercise 10: convert List to Tuple
list1=[10,20,50,"SHWETA",70]
b=tuple(list1)
print(b)

#Exercise 10: SORT Tuple
tuple7=(100,800,600,300,900)
c=list(tuple7)
print(c)
c.sort()
print(c)
d=tuple(c)
print(d)

#list print in []
#tuple print in ()