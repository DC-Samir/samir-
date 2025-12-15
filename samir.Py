# for i in range(1,6): 
#  if i % 2 == 0:
#      print ( f"number {i}is even .")
#  else:
#      print(f"number {i} is odd .")
    
    
# data = [10,20,30,40]
# total = 0
# for num in data:
#     total+= num
#     print (f"added{num}.remaining total is {total}. ")
# print ("total sum is", total )


# student_name=  ["Ram", "Hari", "Sita"] 
# print("--- Email Greetings Generated ---")
# for name in student_name:
#     print(f"hi {name},your course approval is ready!")


# chapter_pages=  [45, 30, 50, 40] 
# print ("--- Book Chapter Summary ---")
# for i pages in :


# number=[4,5,3,2]
# product=1
# for num in number :
#     product *= num
# print ("the product of all number is ", product)


# number=11
# print(f"multiplication table of {number}:")
# for i in range (1,11):
#     print(f"{number} * {i} = {number}* {i}")
    

# my_list=[4,5,3,2]
# reverse_list=my_list[::-1]
# print("reverse_list", reverse_list)


# list1=[1,2,3,4,5] 
# list2=[1,2,3,4,5] 
# common_element=[]
# for num in list1:
#     if num in list2 :
#         common_element.append(num)
# print ("common_element:", common_element)


# lst=[1,2,3,4] 
# print(list[0],list[-1])


# List= [1,2,3,4]
# new_list= {list[0],list[1],list[3]}
# print(new_list)


# 12. Given list is [1,2,3,4,5] separate the elements into odd and even categories
# list= [1,2,3,4,5]
# odd=[]
# even=[]
# for num in list:
#     if num %2==0:
#        even.append(num)
#     else:
#         odd.append(num)
# print("odd numbers:",odd)
# print("even number",even)


# # 13. Write a program to determine whether a given number is a prime number.
# num=int(input("enter a number :"))

# if num > 1 :
#     for i in range(2,int (num** 0.5)+1):
#         if num % i==0:
#             print(num,"is not a prime number")
#             break
#         else:
#             print(num,"is a prime number")
    
# lst = [1, 2, 3, 4, "a", "b"]
# int_list = []
# str_list = []

# for i in lst:
#     if type(i) == int:
#         int_list.append(i)
#     else:
#         str_list.append(i)

# print(int_list)
# print(str_list)


# s = input("Enter string: ")
# digits = 0
# letters = 0

# for ch in s:
#     if ch.isdigit():
#         digits += 1
#     elif ch.isalpha():
#         letters += 1

# print("Digits:", digits)
# print("Letters:", letters)


# username = input("Enter username: ")
# password = input("Enter password: ")

# if len(username) >= 4 and len(password) >= 6:
#     print("Valid")
# else:
#     print("Invalid")


# n = int(input("Enter number: "))

# if n % 2 == 0:
#     print("Even")
# else:
#     print("Odd")


# n = int(input("Enter number: "))
# fact = 1

# for i in range(1, n+1):
#     fact *= i

# print("Factorial =", fact)


# for i in range(1, 9):
#     for j in range(1, 11):
#         print(i, "x", j, "=", i*j)
#     print()


# lst = [1, 2, 3, 4]

# for i in lst:
#     if i <= 2:
#         print(i)


# total = 0
# for i in range(1, 101):
#     if i % 2 != 0:
#         total += i
# print(total)


# total = 0
# for i in range(1, 101):
#     if i % 2 == 0:
#         total += i
# print(total)


# s = "python"

# for ch in s:
#     print(ch)


# lst = [1, 2, 3, 4]
# new = []

# for i in lst:
#     new.append(i*i)

# print(new)


# lst1 = [1, "a", 2.5]
# lst2 = []

# for i in lst1:
#     lst2.append(type(i))

# print(lst2)


# for i in range(105, 6, -7):
#     print(i, end=" ")


# lst = [1,2,3,4,5,6]
# even = 0
# odd = 0

# for i in lst:
#     if i % 2 == 0:
#         even += 1
#     else:
#         odd += 1

# print("Even:", even)
# print("Odd:", odd)


s = "programming"
result = ""

for ch in s:
    if ch not in "aeiouAEIOU":
        result += ch

print(result)
