# name = "zeeshan"
# age = 20
# price= 50.99

# print(name ,  age , price)

# A,B = 10, 20
# Txt = "@"
# print (2*Txt*3)

# name = input("Enter your name: ")
# age = input("Enter your age: ")
# price = input("Enter the price: ")
# # print(name , age , price)
# print("Name: " + name)
# print("Age: " + age)    

# light= input("the colour of light: ")
# if (light == "red"):
#     print("stop")

# elif (light == "yellow"):
#     print("wait")

# elif (light == "green"):
#     print("go")     


# marks =input("Enter your marks: ")
# if (marks >= "90"):
#     print("A+")

# elif (marks >= "80"):   
#     print("A")

# elif (marks >= "70"):
#     print("B")  

# elif (marks >= "60"):
#     print("C")  

# else:  
#      print("F") 

# food =input ("Enter the food: ")
# print("sweet") if food == "cake" or food == "jalebi" else print("not sweet")

# age = input("Enter your age: ")
# vote =("yes","no") [age < 18]
# print(vote)

# p = float(input("Enter the principal amount: "))
# r = float(input("Enter the rate of interest: "))
# t = float(input("Enter the time in years: "))  
# SI = (p * r * t) / 100
# print("Simple Interest: ", SI)

# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# sum = a + b 
# print("The sum of", a, "and", b, "is:", sum)

# number = int(input("Enter a number: "))
# if number % 2 == 0:
#     print(number, "is an even number.")
# else:    print(number, "is an odd number.") 


# number2 = int(input("Enter another number: "))
# if number2 > 0: 
#     print(number2, "is a positive number.")

# elif number2 < 0:
#     print(number2, "is a negative number.") 
# else:    print(number2, "is zero.")


# temperature = float(input("Enter the temperature in Celsius: "))
# if temperature > 30:    
#     print("It's a hot day.")
# elif temperature > 20:
#     print("It's a nice day.")
# elif temperature > 10:
#     print("It's a bit cold.")
# else:    print("It's a cold day.")


# result =  float(input("Enter the result (pass/fail): "))
# if result == 1:
#     print("Congratulations! You passed.")
# elif result == 0:
#     print("Don't worry! You can try again.")
# else:    print("Invalid input. Please enter 1 or 0  .")
 

# if __name__ == "__main__":
#     print("This code is being run directly.")   
# else:    print("This code is being imported as a module.")

# print("This will always be printed.")

# favorite_color = input("Enter your favorite color: ")
# if favorite_color.lower() == "blue":
#     print("Blue is a great choice!")    
# elif favorite_color.lower() == "red":
#     print("Red is a vibrant color!")
# elif favorite_color.lower() == "green":
#     print("Green is a refreshing color!")
# else:    print("That's a nice color too!")


#  number = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(number, "x", i, "=", number * i)

# number = int(input("Enter a number: "))
# for i in range(1, 6):
#     print("hello")

# number1 = int(input("Enter the first number: "))
# number2 = int(input("Enter the second number: "))
# sum = number1 + number2
# print("The sum of", number1, "and", number2, "is:", sum)
      

# side = float(input("Enter the length of the side of the square: "))
# area = side * side
# print("The area of the square is:", area)

# a = int(input("Enter the number: "))
# b = int(input("Enter the number: "))

# if (a >= b):
#     print("true")
# else:
#     print("false")

# string1 = input("Enter the first string: ")
# string2 = input("Enter the second string: ")
# string3 = string1 + string2
# print("The concatenated string is:", string3)

# str = "we are working on python.\n next we will lern DSA in python"
# print( str[0:2])

# str = "i am a  coder"
# # Check if the string ends with 'er' and print the result
# print(str.endswith("er"))
# print(str.capitalize())
# print(str.replace("coder", "programmer"))
# print(str.find("a"))
# print(str.count("am"))
# print(str.rstrip())

# a= input("Enter a number: ")
# b= input("Enter another number: ")
# C=input("Enter the number: ")
# if a > b and a > C:
#     print(a, "is the greatest number.A")
# elif b > a and b > C:
#     print(b, "is the greatest number.B")
# else:    print(C, "is the greatest number. C")

# a = int(input("Enter a number: "))
# if a % 7 == 0:
#     print(a, "is divisible by 7.")
# else:
#     print(a, "is not divisible by 7.")

# marks  =[90, 85, 78, 92, 88]
# print(marks[0])  # Accessing the first element
# print(marks[2])  # Accessing the third element  
# print("marks", marks)
# print("length of marks list is:", len(marks))
# print(max(marks))  # Finding the maximum value in the list
# print(min(marks))  # Finding the minimum value in the list
# print(sum(marks))  # Calculating the sum of all elements in the list
# print(marks[1:4])  # Slicing the list to get a sublist
# print(marks + [95, 89])  # Concatenating two lists
# marks.append(95)  # Adding an element to the end of the list
# print(marks)
# marks.insert(2, 80)  # Inserting an element at a specific index
# print(marks)
# marks.remove(78)  # Removing an element from the list
# print(marks)
# marks.__add__([100])  # Adding an element to the list using __add__ method
# print(marks)
# print(marks.count(90))  # Counting the occurrences of an element in the list
# marks.sort()  # Sorting the list in ascending order
# print(marks)
# marks.reverse()  # Reversing the order of the list
# print(marks)
# print(marks.index(85))  # Finding the index of an element in the list
# print(marks)  # Removing and returning the last element of the list
# print(marks.pop())  # Removing and returning the last element of the list

# moive1=input("Enter a movie name: ")
# moive2=input("Enter another movie name: ")
# moive3=input("Enter the movie name: ")
# favorite_movies = [moive1, moive2, moive3]
# print("Your favorite movies are:", favorite_movies)
# favorite_movies.append("Inception")  # Adding a movie to the list
# print("Updated list of favorite movies:", favorite_movies)
# favorite_movies.sort(reverse=True)  # Sorting the list in reverse order
# print("Sorted list of favorite movies:", favorite_movies)

# collection ={1,2,3,4,5}
# print(type(collection))
# collection.add(6)  # Adding an element to the set
# print(collection)
# collection.copy()  # Creating a copy of the set
# print(collection)
# # collection.clear()  # Removing all elements from the set
# print(collection)
# collection.difference({4, 5})  # Finding the difference between two sets
# print(collection)
# collection.discard(3)  # Removing an element from the set if it exists
# print(collection)
# collection.intersection({2, 3, 4})  # Finding the intersection of two sets
# print(collection)
# collection.union({6, 7, 8})  # Finding the union of two sets
# print(collection)
# collection.update({9, 10})  # Adding multiple elements to the set
# print(collection)   
# # collection.remove(5)  # Removing an element from the set, raises KeyError if not found
# print(collection)
# collection.symmetric_difference({1, 3, 5})  # Finding the symmetric difference between two sets
# print(collection)   
# collection.isdisjoint({11, 12})  # Checking if two sets have no elements in common` 

# count =1 
# while count <=5:
#     print("Count:","hello zeeshan")
#     count += 1

# count1 = 5
# while count1 >= 1:
#     print("Count:", count1)
#     count1 -= 1

# number = 100
# while number>=1:
#     print(number)
#     number -= 1
    
# n= int(input("Enter a number: "))
# print("Multiplication table of", n)
# a=1
# while a <= 10:
#     print(a, "x", n, "=", a * n)
#     a += 1

# number = int(input("Enter a number: "))
# while number<=10:
#     print(number * number)
#     number += 1

# x=36
# tuple =(1,4,9,16,25,36,49,64,81,100)
# x=36
# i=0
# while i < len(tuple):
#     if tuple[i] == x:
#         print("found")
#         break
#     print(tuple[i])
#     i += 1

list =[1,2,3,4,5,6,7,8,9,10]
for i in list:
    print(i)
    if i == 5:
        print("found")
        break

string ="zeeshan"
for char in string:
     if char =="a":
         print("found")
         break
     else:
            print(char)

