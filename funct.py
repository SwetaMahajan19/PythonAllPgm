def fun(a,b):
    print("Shweta")
    print(a+b)

fun(1,2)

#WAP to define a function for sum, difference, multiplication and division
def funSum(a,b):
    print(a-b)
    print(a*b)
    print(a/b)

funSum(5,2)

#WAP to print the even number from a range by defining functions

def funEvenOdd(a):
    if(a%2==0):
     print("even nu");
    else:
     print("odd nu");

funEvenOdd(5)
funEvenOdd(4)

#ctrl+/ for comment

# 1. Write a Python function to find the maximum of three numbers.
def funOne(a,b,c):
   if(a>b):
      if(a>c):
          print(a);
      else:
          print(c);
   else:
      if(b>c): 
       print(b);

funOne(3,9,1)
    
# 2. Write a Python function to sum all the numbers in a list.
def funTwo(a,b,c):
     result=a+b+c;
     print(result);

funTwo(3,9,1)

# 3. Write a Python function to multiply all the numbers in a list.
def funThree(a,b,c):
     result1=a*b*c;
     print(result1);

funThree(3,9,1)

#4. Write Factorial
def fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)
fact(5)

#5Write a Python program to print the even numbers from a given list.
def even_list(l1):
    for i in l1:
        if i%2==0:
            print(i,end=" ")
even_list([1,2,3,4,5,6,7,8,9,10])

#6WAP to print the even number from a range by defining functions

def funOddEven(a,b):
    for i in range(a,b+1):
        if i%2==0:
            print(i)
funOddEven(1,30)

# 3. Write a Python function to multiply all the numbers in a list.
def mul_list_num(list2):
    mul = 1
    for i in list2:
        mul = mul*i
    print(mul)

mul_list_num([20, 30, 50, 60])