# # ***Part 1: (Output,Variables,Input,Comments)

# print("Hello World!","This is my college")

# my_name="Faheema"
# age=19

# my_name="Hafsa"
# age=12

# print("Name:",my_name)
# print("Age:",age)

# print(type(my_name))
# print(type(age))

# cgpa=9.34
# isStudent=True
# print(type(cgpa))
# print(type(isStudent))

# name=input("Enter your name:") #Learning how to take input in python
# print("My name is: "+name) # String Concatenation





# # ***Part-2: (Type Conversion/Casting,Sum Program,String Methods,Keywords)

# age=input("Enter your age:")
# print("My age is:",age)
# print(type(age)) # Type Casting(Done by the programmer)-->Explicit Conversion

# print("After converting our input(string) to int and adding 1 to it, the new age becomes:")
# new_age=int(age)+1
# print(new_age)
# print(type(new_age))

# print("The sum of 1 and 2.5 is:",(1+2.5)) # Type Conversion(Done by the interpreter)-->Implicit Conversion

# name="Tony Stark"
# grade='A'

# # String Operations
# print("Upper Cased String:",name.upper()) # Strings in python are immutable
# print("Lower Cased String:",name.lower())

# # find
# print("The substring ark starts from the index",name.find("ark"))
# print("The substring X is at the index",name.find("X"))

# # replace
# print("The string after replacing Tony with Pony is:")
# print(name.replace("Tony","Pony"))

# # Checking for presence
# print("Is the letter 'S' presence in the above string?")
# print('A' in name) # Returns a boolean value





# # ***Part-3: (Arithmetic,Comparison and Logical Operators & Conditionals(if-else)

# print(2 ** 3) # Signifies power

# # Assignment Operators
# x=2
# x **= 5 # x = x**5
# print(x)

# # Operator Precedence [ () > (*,/) > (+,-) ]

# ans=(2+5)*3
# print(ans)

# # Comparison Operators [ >,<,<=,>=,==,!= ]
# print(1<=2) # Returns a boolean value

# # Logical Operators [ or,and,not ]
# stmt1=3>5
# stmt2=3>2

# print(stmt1 or stmt2) # Returns a boolean value

# print(not (1>2))

# # Conditional Statements
# age=19

# # 'indentation'(proper spacing) is followed in python
# if(age >= 18):
#     print("The person is an adult")
# elif(age<18):
#     print("The person is not an adult")
# else:
#     print("End of code")





# # ***Part-4: (Loops-while,for,break & continue)

# nums=range(5)
# print(nums)

# num=range(1,6) # 1 to 5
# print(num)

# # num=range(start=0,stop,step=1)-->By Default


# counter=1
# while counter<=5:
#     print("Apna College")
#     counter += 1

# print("End of code")


# i=1
# while i<=5:
#     print(i * "*") # Prints the string 'i' no. of times
#     i+=1
# print("End of code")

# i=5
# while i>=1:
#     print(i * "*")
#     i=i-1


# for i in range(5): 
#     print(i)


# for i in range(1,6):
#     print(i)





# # ***Part-5: (list,tuple,set,dictionary)

# # List-Mutable

# marks=[98,99,97,95,93,'F',3.14]
# print("The list of marks is:",marks)
# print("The type of the list is:",type(marks))

# print("The length of marks list is:",len(marks)) # Length
# print("The mark at index 2 is:",marks[2]) # Index
# print("The mark at last index is:",marks[-1]) # -1(last),-2(second last),-3(third last)

# # Slicing a list: (list[si:ei])

# print("One of the sub-list of marks is:",marks[0:3])
# print("One of the sub-list of marks is:",marks[-3:]) # 'ei' will be '0' by default
# print(marks[:]) # Prints the entire list(from ntg(0 by default) to ntg(ei by default))

# print("The elements in the list marks are:")
# for i in marks:
#     print(i,end=",")

# marks.append(50) # append-->Adds an element at the end of a list
# print("\nThe list marks after appending an element is:")
# print(marks)

# marks.insert(0,100) # insert-->Adds an element at a specific index of a list
# print("The list marks after inserting an element at index 0 is:")
# print(marks)

# # Checking for an element in the list marks

# if(96 in marks):
#     print("96 is in the marks list")
# else:
#     print("96 is not in the list 'marks'")

# marks.clear() # Deletes an entire list
# print("The list after clearing it is:")
# print(marks)


# # Tuple-Immutable
# # Tuples can also be created without parenthesis()

# marks=(98,99,97,95,93,95,95)
# print("The tuple 'marks' and type of 'marks' is:")
# print(marks)
# print(type(marks))

# # Elements of a tuple can also be accessed using indices just as lists

# print("The occurrence of 95 in the tuple 'marks' is:",marks.count(95))
# print("The index of 99 in the tuple 'marks' is:",marks.index(99))


# # Set-->Collection of unique items

# marks={98,97,95,96,95,96}
# print("The set is:")
# print(marks)
# print("The no. of elements in the set 'marks' is:",len(marks)) # Duplicate elements are ignored


# print("The elements in the set are:")
# for score in marks:
#     print(score,end=" ")


# # Dictionary-->Collection of key-value pairs

# student={
#     "Math":99,
#     "Physics":97,
#     "Chemistry":99
# }
# print("The student dictionary is:")
# print(student)

# print("The type of the dictionary 'student' is:",type(student))

# print("The marks of physics is:",student["Physics"])

# # Modifications
# student["Physics"]=95
# student["English"]=94

# print("The student dictionary after a modification in a mark and addition of a key-value pair is:")
# print(student)

# print("The key-value pairs in the dictionary 'student' are:")
# for key in student:
#     print(key,":",student[key])


# # Tuples(Immutable) are faster than lists(Mutable)





# # ***Part-6: (Functions,In-built Functions,Module Functions)

# def find_sum(a,b): # Function Def(parameters)
#     return a+b


# sum=find_sum(1,2) # Function Call(arguments)
# print("The sum of 1 and 2 is:",sum)


# # Module Functions-->The collection/a bundle of related info/data

# import math 
# print("The functions present inside a math module are:")
# print(dir(math))


# from math import sqrt

# n=int(input("Enter a number:"))
# squareRoot=sqrt(n)
# print("The square root of",n,"is:",squareRoot)


# import random # This module is used to generate a random number

# print("A random value b/n 0 and 1 is:")
# print(random.random()) # Always returns a random value b/n 0 and 1

# print("A random value from 1 to 11 is:")
# print(random.randint(1,11)) # a and b are inclusive


