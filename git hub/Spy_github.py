# num=(input("Enter a number: "))
# A=list(num)
# smallest=min(A)
# largest=max(A)

# print("The smallest digit is: ", smallest)
# print("The largest digit is: ", largest)

# string="Hello welcome to Spy Github"
# print(list(string))
# print(string.split())

# n=int(input("Enter attempts: "))
# if n<2:
#     print("You have enough attempts")
# else:
#     numbers=[]
#     for num in range(n):
#         number=int(input("Enter a number: "))
#         numbers.append(number)

#     print("The numbers you entered are: ", numbers)
#     print("The largest number is: ", max(numbers))
#     print("The second largest number is: ", sorted(numbers)[-2])

# result=[]

# for num in range(200,300):
#     if num % 7 == 0 and num % 5 != 0:
#         result.append(str(num))

# print(','.join(result))

# numbers=[]
# even=[]
# odd=[]
# for number in range(9):
#     number=int(input("Enter a number: "))
#     numbers.append(number)
#     if number % 2 == 0:
#         even.append(number)
#     else:
#         odd.append(number)  

# print("The numbers you entered are: ", numbers)
# print("The even numbers are: ", even)
# print("The odd numbers are: ", odd)     

# num=(input("Enter a number: "))
# nun=list(num)
# num=sorted(nun)
# print("The smallest digit is: ", num[0])
# print("The largest digit is: ", num[-1])

# num=(input("Enter a number: "))
# smallest=int(num[0])
# largest=int(num[0])

# for digit in num:
#     digit=int(digit)
#     if digit<smallest:
#         smallest=digit
#     if digit>largest:
#         largest=digit   

# print("The largest digit is: ", largest)
# print("The smallest digit is: ", smallest)

# num=(13,34,43,11,35,23,45,67,89,90)
# for number in num:
#     if number % 2 == 0:
#         print(f"{number} is even")
#     else:
#         print(f"{number} is odd")
    # if number % 1 == 0 and number % number == 0:
    #     print(f"{number} is prime")
    # elif number % 2 == 0:
    #     print(f"{number} is not prime")

# num=(13,34,43,11,35,23,45,67,89,90)
# for number in num:
#     palindrome=True
#     if str(number) == str(number)[::-1]:
#         print(f"{number} is a palindrome")
#     else:
#         print(f"{number} is not a palindrome")

# class function:
#     def __init__(self, num):
#         self.num=num

#     def prime(self):
#         count=0
#         for i in range(1,self.num +1):
#             if self.num % i == 0:
#                 count+=1

#         if count == 2:
#             print("prime number")
#         else:
#             print(" not prime number")

# o=function(4)
# o.prime()

    # def even(self):
    #     if self.num % 2 == 0:
    #         return True
    #     else:
    #         return False
    # def palindrome(self):
    #     if str(self.num) == str(self.num)[::-1]:
    #         return True
    #     else:
    #         return False


# def sum_digits(num):
#     total=0
#     for i in str(num):
#         total +=int(i)
#     return total
# print(sum_digits(9989898))

# text ="Data Science is fun. Data analysis is important. and data is everywhere".lower()
# text=text.split()

# words=[]
# for word in text:
#     word = word.strip(".,?")
#     words.append(word)

# freq={}
# for word in words:
#     freq[word]=words.count(word)

# longest=max(words,key=len)
# print(longest)
# print(words)
# print(freq)
    
# def f(n):
#     return 1 if n<=1 else n*f(n-1)

# print(f(5))

# for i in range(3):
#     pass
# print(i)

# def shape():
#     n = 4
#     for i in range(1, n + 1):
#         for j in range(n - i):
#             print(" ", end="")

#         for j in range(1, i + 1):
#             print(j, end="")

#         for j in range(i - 1, 0, -1):
#             print(j, end="")
#         print()
# shape()

# import turtle
# # Create turtle screen
# t = turtle.Turtle()

# # Draw an isosceles triangle
# t.forward(150)       # Base
# t.left(120)
# t.forward(150)       # Equal side
# t.left(120)
# t.forward(150)       # Equal side

# # Keep window open
# turtle.done()

# def second_largest():
#     numbers=[12,45,7,45,30,66,98,90]
#     first=second=None
#     for x in numbers:
#         if first is None or x > first:
#             second=first
#             first=x
#         elif x != first and (second is None or x > second):
#             second=x
#     return second
    
# print(second_largest())

# def valid_password(pw:str) -> bool:
#     if len(pw) < 8 or " " in pw:
#         return False
#     has_upper = has_lower = has_digit = False
#     for ch in pw:
#         if ch.isupper():
#             has_upper = True
#         elif ch.islower():
#             has_lower = True
#         elif ch.isdigit():
#             has_digit = True

#     return has_upper and has_lower and has_digit

# pw="Github123"
# print(valid_password(pw))

# import mysql.connector
# from mysql.connector import Error

# try:
#     connection = mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="root",
#         database="factory"
#     )   
#     if connection.is_connected():
#         print("Connected to the database")

# except mysql.connector.Error as e:
#     print("Error while connecting to MySQL", e)

# finally:
#     if connection.is_connected():
#         connection.close()
#         print("MySQL connection is closed") 

# connection.close()
# print("MySQL connection is closed") 

# import mysql.connector
# from mysql.connector import Error

# try:
#     connection = mysql.connector.connect(
#         host="localhost",
#         user="Saksham",
#         password="Syco",
#         database="factory"
#     )   
#     if connection.is_connected():
#         print("Connected to the database")

# except mysql.connector.Error as e:
#     print("Error while connecting to MySQL", e)

# finally:
#     if connection.is_connected():
#         connection.close()
#         print("MySQL connection is closed") 

# connection.close()
# print("MySQL connection is closed") 

# num = int(input("Enter number: "))
# prime = True
# if num <= 1:
#     prime = False
# for i in range(2, num):
#     if num % i == 0:
#         prime = False
#         break
# print("Prime" if prime else "Not Prime")

# rev = str(num)[::-1]
# if str(num) == rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * fact(n-1)

# print("Factorial =", fact(num))

# s = 0
# temp = num
# while temp > 0:
#     s = s + temp % 10
#     temp = temp // 10
# print("Sum of digits =", s)

# s = 0
# temp = num
# power = len(str(num))
# while temp > 0:
#     digit = temp % 10
#     s = s + digit ** power
#     temp = temp // 10

# if s == num:
#     print("Armstrong")
# else:
#     print("Not Armstrong")

# import numpy as np
# black=np.array([[1,2,3],[4,5,6],[7,8,9],
# [1,2,3],[4,5,6],[7,8,9],
# [1,2,3],[4,5,6],[7,8,9]])
# print(black.shape)
# print(black.ndim)
# print(black.size)
# print(black.dtype)
# print(black.itemsize)
# print(black.data)
# print(black)


def calculate_bill(units):

    if units <= 100:
        bill = units * 5

    elif units <= 200:
        bill = (100 * 5) + (units - 100) * 7

    else:
        bill = (100 * 5) + (100 * 7) + (units - 200) * 10

    if bill > 2000:
        bill = bill + (bill * 5 / 100)

    return bill


units = int(input("Enter electricity units: "))

total_bill = calculate_bill(units)

print("Total Electricity Bill: ₹", total_bill)



def deposit(balance, amount):

    if amount > 0:
        balance = balance + amount
        print("Deposit Successful")

    else:
        print("Invalid Deposit Amount")

    return balance

def withdraw(balance, amount):

    if amount <= 0:
        print("Amount must be greater than 0")

    elif amount % 100 != 0:
        print("Enter amount in multiples of 100")

    elif balance - amount < 500:
        print("Minimum 500 balance required")

    else:
        balance = balance - amount
        print("Withdrawal Successful")

    return balance

balance = 5000
count = 0

while True:

    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        print("Your Balance:", balance)

    elif choice == 2:

        amount = int(input("Enter Deposit Amount: "))
        balance = deposit(balance, amount)

        print("Balance:", balance)

    elif choice == 3:

        amount = int(input("Enter Withdrawal Amount: "))
        balance = withdraw(balance, amount)

        print("Balance:", balance)

    elif choice == 4:

        print("Thank you!")
        break

    else:

        count = count + 1

        print("Invalid Choice")
        print("Attempts:", count)

        if count == 3:
            print("3 Invalid Choices. Program Closed!")
            break






























