#Exercise 1: Perform Basic Set Operations

#Exercise 2: Union of Sets
#Exercise 3: Intersection of Sets
##Exercise 4: Difference of Sets
#Exercise 5: Symmetric Difference
#Exercise 6: Add a list of Elements to a Set
#Exercise 7: Set Difference Update
#Exercise 8: Remove Items From Set Simultaneously
#Exercise 9: Check Subset
#Exercise 10: Check Superset
# Create a Set: Create a set named fruits containing “apple”, “banana”, “mango”, and “orange”.
#dd Element: Add “grape” to the fruits set.
#Remove Element: Remove “banana” from the fruits set.
#Discard Element: Try to discard “mango” from the fruits set.

#Exercise 1: Perform Basic Set Operations
fruits = {"apple", "banana", "Manago", "orange" }
print(fruits)

fruits.add("grape")
print(fruits)

fruits.remove("banana")
print(fruits)

fruits.discard("manago")
print(fruits)

#Exercise 2: Union of Sets
set1 = {1,2,3}
set2 = {3, 4,5,6}

union_set = set1 | set2
print(union_set)


#Exercise 3: Intersection of Sets
intersection = set1 & set2
print(intersection)

#Exercise 4: Difference of Sets
difference = set2-set1
print(difference)

#Exercise 5: Symmetric Difference

symmertricvalue = set1.symmetric_difference(set2) 
print(symmertricvalue)

#Exercise 6: Add a list of Elements to a Set

list= [20,65,22.22]
set1.update(list)
print(set1)


#Exercise 7: Set Difference Update

set1.difference_update(set2) # sub 
print(set1)

#Exercise 8: Remove Items From Set Simultaneously
set1.difference_update({2,3,6})
print(set1)

#Exercise 9: Check Subset
set3= {20,11,2.2,"YZ",55, 1000,63,1,2,3,4}
set4= {1000,2.2,3}
set5 = set4.issubset(set3)
print(set5)  # True

set3= {20,11,2.2,"YZ",55, 1000,63,1,2,3,4}
set4= {1000,2.2,5}
set5 = set4.issubset(set3)
print(set5)  # False

#Exercise 10: Check Superset
set3= {20,11,2.2,"YZ",55, 1000,63,1,2,3,4}
set4= {1000,2.2,3}
set5 = set4.issuperset(set3)
print(set5)  #false