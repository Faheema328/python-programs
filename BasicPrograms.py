# # 1.Sum of 2 numbers

# a=int(input("Enter 1st number:"))
# b=int(input("Enter 2nd number:"))

# sum=a+b

# print("The sum of",a,"and",b,"is:",sum)



# # 2. Taking three prices as input, then prints their total bill and average price

# print("Enter the prices of 3 products:")

# product1=float(input("1st:"))
# product2=float(input("2nd:"))
# product3=float(input("3rd:"))

# total=product1+product2+product3
# print("The total bill amount is:",total)

# avg=total/3
# print("The average of all the prices is:",avg)



# # 3. Taking a superhero name as input and prints True if it starts with "S" or "s", otherwise False
# superHero=input("Enter a superhero name:")
# if(superHero.startswith(("S","s"))): # Tuple lets startswith() check multiple prefixes ("S" or "s") in one call
#     print(superHero,"starts with S/s")
# else:
#     print(superHero,"does not start with S/s")



# # 4. Printing even numbers from 0 to 10 using a for loop

# print("Even numbers from 0 to 10 are:")
# for i in range(0,11):
#     if(i%2==0):
#         print(i)


# print("Even numbers from 0 to 10 are:")
# for i in range(0,11,2): # range(start,stop,step)
#     print(i)



# # 5.Printing multiples of 3(Until 50) with the demonstration of 'break' & 'continue'(Jumping Statements) 

# print("The multiples of 3 are:")
# for i in range(1,51):
#     if(i==21):
#         continue
#     if(i==31):
#         break
#     if(i%3==0):
#         print(i)



# # 6.Printing all the odd numbers from 1 to 20

# print("Odd numbers from 1 to 20 are:")
# for i in range(1,21):
#     if(i%2 != 0):
#         print(i)



# # 7.Printing the table of '57'

# print("The table of 57 is:")
# for i in range(1,11):
#     print("57 x",i,"=",57*i)



# # 8.Taking two numbers as input from the user and print the first number b/n 1 and 1000 that is divisible by both a and b
# a=int(input("Enter a number:"))
# b=int(input("Enter another number:"))

# for i in range(1,1001):
#     if(i%a==0 and i%b==0):
#         print(i,"is the 1st number b/n 1 and 1001 which is divisible by both",a,"and",b)
#         break



# # 9.Store Tony Stark's details, then take his superhero name as input and print it

# first_name="Tony"
# last_name="Stark"
# age=53
# height=1.85
# superHeroName=(input("Enter tony's superhero name:"))
# print("Tony's superhero name is:",superHeroName)



# # 10.Printing all the unique roll nums in the list

# rollNumbers=[101,105,102,101,108,105,110]
# unique=set(rollNumbers)

# print("All the unique roll nums in the list are:")
# print(unique)



# # 11.Given employee records as a list of tuples (Employee ID, Employee Name, Salary), We need to ask the user to enter an Employee ID and search for it inside the records

# records=[
#     (101,"Alice",50000),
#     (102,"Bob",65000),
#     (103,"Charlie",45000)
# ]

# emp_id=int(input("Enter the id of an employee:"))

# for emp,name,salary in records:
#     if(emp==emp_id):
#         print("The tuple containg the employee id",emp_id,"is:")
#         print("(",emp,name,salary,")")
#         break
#     else:
#         print("The employee is not found")
#         break


# # 12.A function to check whether a number is odd or even

# n=int(input("Enter a number:"))

# def even_odd(n):
#     if(n%2==0):
#         print(n,"is an even number")
#     else:
#         print(n,"is an odd number")

# even_odd(n)



# # 13.A function to return the average marks if a list of marks is passed as a parameter

# list=[10,20,30,40,50]
# print("The list is:")
# print(list)

# def avg_marks(list):
#     avg=sum(list)/len(list)
#     return avg

# average=avg_marks(list)
# print("The average of the marks in the list is:",average)



# # 14.A function to print if a number is prime or not

# n=int(input("Enter a number:"))

# def is_prime(n):
#     count=0
#     for i in range(1,n+1):
#         if(n%i==0):
#             count=count+1
#     if(count==2):
#         print(n,"is a prime number")
#     else:
#         print(n,"is not a prime number")

# is_prime(n)



# # 15.A function to count the no. of vowels in a string

# name=input("Enter your name:")

# def vowel_count(name):
#     count=0
#     for ch in name:
#         if(ch in "aeiou"):
#             count=count+1
#     return count

            
# vowelCount=vowel_count(name)
# print("The total no. of vowels in the string",name,"is:",vowelCount)

