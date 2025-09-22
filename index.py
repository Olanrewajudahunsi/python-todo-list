
#num1 =8
# # #num2 =10
# # print (num1-2)
# # print (num1 >=num2)
# # print (True or False)
# # print (True or False
# # print (num2<= num1)
# #weight=int(input("enter your weight:")
# #heigt=int(input("enter your height:")
# print (your BMI is",weight/height:")
# user =input (your name:")
# # print ("hello",user)
# name = input ("what is your name?:")
# age = input ("how old are you?")
# print("this is", name,"i am",age)
# fruit = ["orange", "mango", "cashew"]
# print("fruits")
# print(len ["fruit"])
# print(fruits[0])
# print(type(fruits))

# # tuple
# animals = ("Goat","cat","sheep", "Hen")
# # print (animals)
# print (type(animals))
# print (animals [2])

# # dict
# #students = {"name":"ade", "ade","age"12, "school" "OIC", "is_present": True, "grade": 3.7 }
# print (students)
# print (students ["name"])

# # set
# students_age = {12, 4, 7, 8, 9}
# print (typen(students_age))

# # casting
# no_of_voters = "234"
# response = int(no_of_voters)
# print (type(response))
# print (type(no_of_voters))

# # conditioner statement

# # age = 9
# age = int (input ("what is your age? "))
# if (age >= 18):
#    print ("you are eligible to vote.")
# else:
#     print ("you are not eligible to vote.")

# c = 45
# d = 23
# if (c < d):
#     print ("c is less than b")
# else:
#     print("c is greater than b")

 #Assignment
# score = int(input ("what is your score?:"))
# if (score >70):
#     print ("A")
# elif (score >=60):
#     print ("B")
# elif (score >=50):
#     print("c")
# elif (score >=45):
#       print ("E")
# else:
#       print("F")
      
      #Loop
      # while Loop
      #i = 2
      # while i <10
      #   print (i +2)
      #   i+=1
      
#  = 1
# while i < 6:
 #   i += 1
  #  if i == 3:
  #      continue

#    if m % 2 == 0
        # print(m)
# else
    # print ("not funtional")
    # the for Loop
    # name = ["Ade","John","Ilyas","Isiaq", "David","Yinka",]
    # for name in names:
    #    print(name)
# for X in range (10):
#   print (x)       
# h = 1
# while h < 13:
#   h += 1
#   print ("2 x",  h,"=",2 * h )
   
   #Assignment
#  x = 1
# for x in range (1,12,1):
#   x +=1
#   print("3 x " ,x,"=",3 * x,"  ", "4 x ",x, "=",4 * x, "  ","5 x ",x,"=", 5 * x," ","6 x ",x, "=", 6 * x,"  ","7 x ", x ,"=", 7 * x)


#greet = "Hello python!"
#print(len (greet))
#print(greet.upper())
#print(greet.lower ())
#print(greet .capitalize())
#print(greet.replace("!","@"))

#name = "mariam"
#age = 12

#print("my name is {}. I am{} years old" .format (name,age))
#print(f' This is {name}. she is {age} years old.')

#Class work
# P = int(input("princpal:")) 
# R  = int(input("Rate : "))
# T = int(input("Time : "))
# print ("SI = ", P*R*T/100)  



#first_name = input("Enter your first name:"
# las_name = input ("Enteryour Last name:")
# name = f" {first_name} {Last_name}"
#print int (name.capitalize ())
# number = int (input ("Number:"))
# if (number > 0):
#   print ("positive")
# elif(number < 0):
 # print ("positive")
 # elif(number < 0):
#  print ("Negative")
# else
#   print("Negative")

 #python Array
#days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
#print (days [3])
#print (len (days))
#days.append ("weekdays")
#days.pop(1)
#print (days)
#days.remove("Friday")
#days.sort(reserve=True)
 #days.reverse()
#print(days)
 
 #python function
# def calculate():
   # a = 6
 # calculate()
    
   #   print(x, y, z):
#times (10, 6)
          
          #write a code that calculate the area of a circle pi
          
         # def area_of_circle(r):
         #  n = 22/7
          #  r =int(input("r ="))
          #  print(n** 2)
          #  area_of_circle(int(input("r = "))
          #  print (n * r **2)l 
          
      # code to detect prime number if the number
                  
# def prime():
#    number = int(input("Enter: "))
#    if number > 1:
#       for i in range (2,number):
          
#          if(number % i)  == 0:
#             print("is not a prime Number")
#             break
#          else:
#             print("is a prime number")
#    else:
#       print("is not a prime number")
# prime()
              
  # Lambda function
# a = int(input("enter a number:"))
# b = int(input("enter a number"))                
# x  = lambda a ,  b : a - b
# print
      
      #Assignment
   #Ask The user To enter 5 numbers 
   
# Numbers = []
#    for i in range (5) :
#      num = int(input(f "Enter number {i+1}:"))
#      numbers.append (num)
     
#      # print the list
#      print ("Numbers Entered :" , max (numbers))
     
#      # print maximum and minimum
#      print("maximum number:", max (numbers))
#      print("minimum number:" min(numbers))
     
     
   #palindrome
def is_palindrome():
  # convert word to lowercase for faireness
  check_palindrome = input("Enter a word: ")
  word = check_palindrome.lower()
  res= word[::-1]

  if (word == res ): 
   print(f'{word} is a palindrome') # True
  else:
     print(f"{word} is not a palindrome")# False
is_palindrome()
  #create dictionary of employees
#   employee = {
#     "isiaq": 50000,
#     "olamide": 60000,
#     "Olanrewaju" :70000
#   }
   # print all employees print("employees and salaries:")
   
   
# for name, salary, in employees. items():
#    print(name, ":", salary)
      
#       #increase each salary by 10%
#    for name in employees:
#       employees[name] = employees [name]
#       print(" after 10% salary increases:")
#       for name, salary in employee.item():
#             print(name, ":", salary)


#python JSON
import json
# x ='{"name" "john", "age": 30, "city": "New York", "car":null}.
# x = json.loads(x)
# print(y["name"])
# print(type(x))
# print(type(y))
# b = {"name":"john",}
         
#     List Comprehension

#file handling
with open("demofile.text", "r")as f:...
f.close()
with open("demofile.txt", "r")as f:
 read_context = f.read()  
print(read_content)
