# # arru = [1,2,3,4,5,6,"jai","ravvi",7,8,9]
# # arru.append(99)
# # print(arru)
# # x = 15
# # if x > 10:
# #     if x % 2 == 0:
# #         print('Big even')
# #     else:
# #         print('Big odd')
# # else:
# #     print('Small')
# # for i in range(5, 0, -1):
# #     if i % 2 == 0:
# #         continue
# #     print(i, end=' ')
# # count = 0
# # while count < 3:
# #     count += 1
# #     print(count * 2)
# # for ch in 'python':
# #     if ch == 'h':
# #         break
# # for i in range(1, 4):
# #     for j in range(1, i + 1):
# #         print(j, end='')
# #     print()
# # total = 0
# # for n in range(1, 8):
# #     if n % 3 == 0:
# #         continue
# #     total += n
# # print(total)
# # n = 305
# # digits = 0
# # while n > 0:
# #     n //= 10
# #     digits += 1
# # print(digits)
# # out = ''
# # for ch in 'programming':
# #     if ch == 'i':
# #         break
# #     if ch == 'a':
# #         continue
# #     out += ch
# # print(out)
# # x = 1
# # while x < 50:
# #     x *= 2
# # print(x)
# # age = int(input('Enter age: '))
# # if age >= 18:
# #   print('Adult')
# # total = 50
# # # print('Total' , total)
# # x = 10
# # if x == 10:
# #     print('Ten')
# # age = 15
# # if age >= 18:
# #     print('Adult')
# # elif age >= 13:
# #     print('Teen')
# # else:
# #     print('Child')
# # i = 1
# # while i <= 5:
# #     print(i)
# #     i+=1
# # total = 0
# # for i in range(1,11):
# #     total += i
# # print(total)
# # i = 0
# # for i in range(3):
# #     print(i)

# # user_num = 34
# # count=0
# # while count<7:
# #     user = int(input("enter the num : "))
# #     count+=1
# #     if user > user_num:
# #         print("to high")
# #     elif user < user_num:
# #         print("to low")
# #     elif user == user_num:
# #         print("Correct")
   
# # ages = [19,22,19,24,20,25,26,24,25,24]
# # ages.sort()
# # print(ages)

# # min_age = min(ages)
# # max_age = max(ages)

# # print(f"max age : {min_age} ")
# # print(f"min ages : {max_age} ")

# # a = sum(ages)/len(ages)
# # print(a)

# # age_range = max(ages) - min(ages)
# # print(age_range)

# # fruits = ['apple','mango','kiwi']
# # for i in range(len(fruits)):
# #     print(fruits[i].upper())
  
# # part ={
# #     'key':"lock",
# #     'up':"down",
# #     'good':"bad",
# #     'very well':"excellent",
# #     'not good':"not well"
# # }

# # for key in part:
# #     print(key)

# # for value in part.values() :
# #     print(value)

# # for key , value in part.items():
# #     print(key, ":" ,value)

# # print(part.items())

# dog ={
#     'name':"pakistani bully",
#     'breed':"pitbull",
#     'colour':"black",
#     'legs': 4,
#     'age': 5
# }
# for key , value in dog.items():
#     print(key, ":" ,value)

# student = {
#     'first_name':"cherry",
#     'last_name':"singh",
#     'gander':"male",
#     'age': 19,
#     'marital status':"unmarried",
#     'skills':"singing",
#     'country':"india",
#     'city':"saharanpur",
#     'address':{
#         'village':"rampur",
#         'block':"nakur",
#         'town':"nakur"
#     }
# }
# print(student.__len__())
# print(student['address'].items())
# student['skills']='playing cricket','drawing'
# print(student['skills'])
# print(student)
# for key in student:
#     print(key)
# for values in student.values():
#     print(values)
# for key , value in  student.items():
#     print(key , ":" , value)
# print(student.pop())
# # print(student.popitem())

# def saksham ():
#     print("mdm ji says hello")

# saksham()

# def saksham (name):
#     print(f"{name} says hello ")

# saksham('saksham')

# def saksham(name):
#     print(name," says hello")

# name = input("Enter your name : ")
# saksham(name)    

# def shy(name,age=20,city="unknown"):
#     return f"my name is {name} and i am {age} year old and i am from {city}"
# print(shy('shyco',28,'bombay'))

# def calcu(num):
#     if num>=4:
#         return num/(num-3)
#     print(num)
# try:
#     calcu(0)
#     calcu(1)
#     calcu(2)
#     flat(3)
#     calcu(3)

# except NameError as it:
#     print(it)
    
# except:
#     print("num: num is not define")

# my_dict={'a':1,'b':2,'c':3}

# try:
#     print(outfit)

# except TypeError as h:
#     print(h)

# except NameError as u:
#     print(u)

# except AttributeError as e:
#     print(e)

# f = open("newfile.txt",'a')
# f.write("waliya")
# f.close

# f =open('newfile.txt','w')
# line=(f.writelines(["vaibhavroy\n","Tonyroy\n"]))
# f.close

# f = open('newfile.txt','a')
# line = f.writelines(["anmolroy\n","aswaniroy\n"])
# f.close

# with open('newfile.txt','r') as file:
#     cotent =file.read()
#     print(cotent)

# import csv
# rows=[
#     ["Name","Age","City","country"],
#     ["Arrya",18,"Delhi","India"],
#     ["jass",19,'katmandu',"srilanka"]
# ]

# with open('people.cvs','w') as file:
#     writer=csv.writer(file)
#     writer.writerows(rows)

# def file(file):
#     with open("newfile.txt",'a') as file:
#         file.write("jassa dhillon\n ")
#         print(file)
    



















































