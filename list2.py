#Perform Basic List Operations
numbers = [10, 20, 30, 40, 50]

# Access Elements
print("Third Element:", numbers[2])

# List Length
print("Length of List:", len(numbers))

# Check if Empty
if(len(numbers) == 0):
 print("List is Empty")
else:
 print("List isa Not Empty")

##Perform List Manipulation
numbers = [100, 150, 250, 350, 450]

# Change Element
numbers[1] = 200
print("After Changing Second Element:", numbers)

# Append Element
numbers.append(600)
print("After Appending 600:", numbers)

# Insert Element
numbers.insert(2, 300)
print("After Inserting 300:", numbers)

# Remove Element by Value
numbers.remove(600)
print("After Removing 600:", numbers)

# Remove Element by Index
numbers.pop(0)
print("After Removing Element at Index 0:", numbers)

#Sum and Average of List
numbers = [10, 20, 30, 40, 50]

total =sum(numbers)
average = total /len(numbers)

print("Sum:", total)
print("Average:", average)

##reverse list
numbers = [1, 2, 3, 4, 5]

numbers.reverse()

print("Reversed List:", numbers)

##Turn Every Item into Square
numbers = [1, 2, 3, 4, 5]

square_list = []

for i in numbers:
 square_list.append(i**2)

print("Square List:", square_list)

###Find Maximum and Minimum
numbers = [15, 45, 12, 67, 34]

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

##Count Occurrences
numbers = [1,2,3,2,4,2,5]

count = numbers.count(2)

print("Occurrences of 2:", count)

##sort+copy
numbers = [50, 10, 40, 20, 30]

numbers.sort()

print("Sorted List:", numbers)

#copy
numbers = [10,20,30,40]

copy_list = numbers.copy()

print("Original List:", numbers)
print("Copied List:", copy_list)

##combine 2 list
list1 = [1,2,3]
list2 = [4,5,6]

combined = list1 + list2

print("Combined List:", combined)