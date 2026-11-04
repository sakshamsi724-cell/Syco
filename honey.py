# def divided(num01,num02):
#     num01=int(input("Enter he num: "))
#     num02=int(input("Enter the num: "))
#     try:
#         print(num01/num02)
#     except ZeroDivisionError as divide:
#         print(divide)
#     else:
#         print("done")
#     finally:
#         print("done already")

# class student:
#     school_name="NSTI Dehradun"

#     def __init__(self,name,age):
#         self.name =name
#         self.age =age

#     def get_details(self):
#         print(f"student name {self.name} and student age {self.age}")

# o=student("saksham",19)
# o.get_details()

# j=student("anmol",18)
# j.get_details()

# class Animal:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def Dog(self):
#         return(self.name,self.age)

#     def get_details(self):
#         print(f"His name is {self.name} and age is {self.age}")

# object =Animal("jack",3)
# object.get_details()                
        
# class grandfather:
#     def __init__(self,name):
#         self.name = name

# class father(grandfather):
#     def __init__(self,name,job):
#         super().__init__(name)
#         self.job=job

# class child(father):
#     def __init__(self,name, job,post):
#         super().__init__(name, job)
#         self.post=post

#     def output(self):
#         print(f"{self.name} {self.job} {self.post}")

# c =child("jonty","Govt.Employee","DGP")
# c.output()

# class grandfather:
#     def __init__(self,name,job):
#         self.name = name
#         self.job = job

# class father(grandfather):
#     def __init__(self,name,job):
#         super().__init__(name,job)

#     def out(self):
#         print(f"{self.name,self.job}") 
  
# class child(grandfather):
#     def __init__(self,name, job,post):
#         super().__init__(name, job)
#         self.post=post

#     def output(self):
#         print(f"{self.name} {self.job} {self.post}")

# c =child("jonty","Govt.Employee","DGP")
# c.output()
# j=father("morish","Bussiness")
# j.out()


# class Bank_Account:
#     def __init__(self,name,bank,Balance=0):
#         self.name=name
#         self.bank=bank
#         self.balance=Balance

#     def Deposit(self,ammount):
#         self.balance +=ammount
#         print(f"deposite {ammount}. New Balance : {self.balance}")

#     def withdrwal(self,ammount):
#         if ammount > self.balance:
#             print("Not enouhg balance!")
#         else:
#             self.balance -= ammount
#             print(f"withdrawal {ammount}. New balance : {self.balance}")

#     def check_balance(self):
#         print(f"Account holder: {self.name}, Bank name: {self.bank}, Account balance: {self.balance}")

# hold = Bank_Account("Saksham Waliya","Boi",10000)
# hold.check_balance()
# hold.Deposit (4999)
# hold.withdrwal (5999)
# hold.check_balance()


# class Father:
#     def __init__(self):
#         self.__salary=100000

#     def __Upi(self,ammount):
#         self.__salary -= ammount

#     def __send_reciept(self):
#         print(f"Current Balance is : {self.__salary}")

#     def main(self):
#         ammount =int(input("Enter the ammount: "))
#         self.__Upi(ammount)
#         self.__send_reciept()

# father = Father()
# father.main()

# import requests
# from bs4 import BeautifulSoup 

# def scrap_exm():
#     url ="https://aimicrodegree.org/category-details/101#m3t1069"
#     responce =requests.get(url)

#     if responce.status_code ==200:
#         soup =BeautifulSoup(responce.text, 'html.parser')
#         title = soup.title.get_text()
#         print(f"Title of the page : {title}")

# if __name__ == "__main__":
#     scrap_exm()

# import requests
# from bs4 import BeautifulSoup

# url="https://books.toscrape.com/"
# responce = requests.get(url)
# soup = BeautifulSoup(responce.text, 'html.parser')

# h3 =(soup.find("h3"))
# print(h3.a['title'])

# import requests
# from bs4 import BeautifulSoup

# url="https://books.toscrape.com/"
# responce = requests.get(url)
# soup = BeautifulSoup(responce.text, 'html.parser')

# all_product=soup.find_all("h3")
# for i in all_product:
#     print(i.a["title"])











































































































































































