# Exercise 1: Print first 10 natural numbers using while loop
#Exercise 2: Calculate sum of all numbers from 1 to a given number
#Exercise 3: Print multiplication table of a given number
#Exercise 4: Display numbers from a string using a loop
##Exercise 5: Count the total number of digits in a number
# Display numbers from -10 to -1 using for loop
#Display a message “Done” after the successful execution of the for loop

# Exercise 1: Print first 10 natural numbers using while loop
a=1
while a<=10:
    print(a)
    a+=1


    ##Exercise 5: Count the total number of digits in a number
num = int(input("Enter a number: "))
sum = 0
while num!=0:
    r=num%10
    sum =sum+r 
    num=num//10  
print("The sum of all numbers from 1 to", num, "is", sum)

#Exercise 2: Calculate sum of all numbers from 1 to a given number

num1=int(input("Enter a number"))
sum=0
i=1
while i<=num1:
    sum=sum+i
    i+=1
print("The sum of all numbers from 1 to", num1, "is", sum)  

#Exercise 3: Print multiplication table of a given number
cnt=int(input("Enter number"))
i=1
while i<=10:
    print(cnt*i)
    i+=1

# Display numbers from -10 to -1 using for loop
#Display a message “Done” after the successful execution of the for loop
i=-10
while i<=-1:
  print(i)
  i-=1

#Exercise 4: Display numbers from a string using a loop
#count=0
#i=0
#str=input("Enter string")   
#while i<len(str):
#     count+=1
#print("Length of str",count)    
#print("Length=",len(str)) 

# Display numbers from -10 to -1 using for loop
#Display a message “Done” after the successful execution of the for loop
i=-10
while i<=-1:
  print(i)
  i-=1
