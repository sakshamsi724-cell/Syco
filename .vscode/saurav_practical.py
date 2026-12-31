# celsius = float(input("Enter temperature in Celsius: "))
# cm = float(input("Enter length in centimetres: "))
# fahrenheit = (celsius * 9/5) + 32
# kelvin = celsius + 273.15

# metres = cm // 100          
# remaining_cm = cm % 100     
# square_length = cm ** 2    

# print("\n--- Data Types Before Conversion ---")
# print("Type of celsius input:", type(celsius))
# print("Type of cm input:", type(cm))

# # Display formatted results using format() method with aligned values
# print("\n--- Science Laboratory Unit Converter ---")
# print("Temperature Results:")
# print("  Celsius:    {:.2f} °C".format(celsius))
# print("  Fahrenheit: {:.2f} °F".format(fahrenheit))
# print("  Kelvin:     {:.2f} K".format(kelvin))

# print("\nLength Results:")
# print("  Input Length:      {:.2f} cm".format(cm))
# print("  Converted Metres:  {} m and {} cm".format(metres, remaining_cm))
# print("  Square of Length:  {:.2f}".format(square_length))

# # Display data types after conversion
# print("\n--- Data Types After Conversion ---")
# print("Type of fahrenheit:", type(fahrenheit))
# print("Type of metres:", type(metres))

# class InvalidAgeError(Exception):
#     pass

# class InvalidMarksError(Exception):
#     pass

# name = input("Enter student name: ")

# assert name != "", "Student name cannot be empty!"

# while True:
#     try:
#         age = int(input("Enter student age (17-30): "))

#         if age < 17 or age > 30:
#      raise InvalidAgeError("Age must be between 17 and 30!")



# numbers=[12,75,150,180,145,525,50]

# for num in numbers:
#     if num>150:
#         print(f"Number is greater than 150 : {num}")
#         continue
#     elif num % 5 == 0:
#         print(num)
#     elif num > 500:
#         print(num)
#         break
        
# num = int(input("Enter a number: "))
# if num % 2 ==0:
#     print("Even")
# else:
#     print("Odd")

prime_number = int(input("Enter a number to check prime: "))
if prime_number > 1:
    for i in range(2, int(prime_number/2) + 1):
        if (prime_number % i) == 0:
            print(prime_number, "is not a prime number")
            break
    else:
        print(prime_number, "is a prime number")

 




































