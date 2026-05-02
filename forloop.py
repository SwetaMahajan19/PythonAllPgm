for i in range(2,5):
    print(i)
# Exercise : Print first 10 natural numbers using for loop
for i in range(1,11):
    print(i)


# Exercise 2: Calculate sum of all numbers from 1 to a given number
num = int(input("Enter a number: "))
sum = 0
for i in range(1, num + 1):
    sum += i
print("The sum of all numbers from 1 to", num, "is", sum)

# Exercise 4: Display numbers from a string using a for loop
num=int(input("enter a number"))

for i in str(num):
    
    print(i)

#Exercise 5: Count the total number of digits in a number using for loop1

num = int(input("Enter a number: "))
count = 0
for i in str(num):
    count += 1

print("The total number of digits in", num, "is", count)