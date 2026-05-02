d1={"Name":"Rishi",
    "Age":30,
    "Gender":"F"
    }
print(d1["Age"]) #print key value


#Exercise 1: Perform basic dictionary operations
print(d1["Name"])

name=["SHW","Maha"]
ages=[25,30]
age_dict={name:age for name,age in zip(name,ages)}
print(age_dict)

#Exercise 2: Perform dictionary operations
my_dict = {'name': 'Alice', 'age': 35, 'city': 'New York','profession':'Doctor'}
# Perform following operations on given dictionary
# Add New Key-Value Pair: Add a new key-value pair, 'profession': 'Doctor', to the dictionary and print the updated dictionary.
# Modify Value: Change the value of the age key to 40 in the dictionary and print the updated dictionary.
# Access Key: Print the value associated with the city key.
del my_dict["profession"]
print(my_dict)

# Exercise 3: Dictionary from Lists
list1=["name1","name2","name3","name4"]
list2=["class1","class2","class3","class4"]
print(list1)
print(list2)
list_dict={a:b for a,b in zip(list1,list2)}
print(list_dict)

# Exercise 4: Clear Dictionary
list_dict.clear()
print(list_dict)

# Exercise 5: Merge two Python dictionaries into one
d2={"Name":"Shweta","TrainingBatch":"Weekend","Timing":11}
d3={"city":"Pune","Country":"India"}
d4={**d2,**d3}
print(d4)

# Exercise 6: Count Character Frequencies ***
d5 = "Welcome to Uncodemy"
c = {}
for i in d5:
    if i in c:
        c[i] += 1
    else:
        c[i] = 1
print(c)


# Exercise 7: Access Nested Dictionary
my_dict=sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(my_dict["class"])
print(my_dict["class"]["student"])
print(my_dict["class"]["student"]["marks"])
print(my_dict["class"]["student"]["marks"]["history"])



# Exercise 8: Print the value of key ‘history’ from nested dict
print(my_dict["class"]["student"]["marks"]["history"])

# Exercise 9: Modify Nested Dictionary
my_dict = {
    'emp1': {'name': 'amar', 'salary':  7500},
    'emp2': {'name': 'deep', 'salary': 8000},
    'emp3': {'name': 'singh', 'salary': 500}
}
print(my_dict)
my_dict["emp3"]["salary"]=8500
print(my_dict)


# Exercise 10: Initialize dictionary with default values 
my_dict = {'name': 'Alice', 'age': 35, 'city': 'New York'}
# Perform following operations on given dictionary
# Add New Key-Value Pair: Add a new key-value pair, 'profession': 'Doctor', to the dictionary and print the updated dictionary.
# Modify Value: Change the value of the age key to 40 in the dictionary and print the updated dictionary.
# Access Key: Print the value associated with the city key.
# Given:
# employees = ['Kelly', 'Emma']
# defaults = {"designation": 'Developer', "salary": 8000}
# Expected output:
# {'Kelly': {'designation': 'Developer', 'salary': 8000}, 'Emma': {'designation': 'Developer', 'salary': 8000}}
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}
my_dict = {}
# for employee in employees:
#     my_dict[employee] = defaults
# print(my_dict)
my_dict = dict.fromkeys(employees, defaults)
print(my_dict)

