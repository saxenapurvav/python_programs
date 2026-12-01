#1
amount = float(input("Enter purchase amount: "))
if amount >= 5000:
    discount = amount * 0.20
elif amount >= 3000:
    discount = amount * 0.10
elif amount >= 1000:
    discount = amount * 0.05
else:
    discount = 0
print("Discount:", discount)
print("Final amount to pay:", amount - discount)
#2
a=int(input("Enter your number:"))
if a<0:
    print("The number",a,"is negative")
elif a>0:
    print("The number",a,"is positive")
else:
    print("The number",a,"is zero")
   #3
a=int(input("Enter your number:"))
if a%2==0:
    print("The number",a,"is even")
else:
    print("The number",a,"is odd")


# #4
# x=float(input("Enter the first number:"))
# y=float(input("Enter the second number:"))
# z=float(input("Enter the third number:"))
# if x>=y and x>=z:
#     print (x,"is greater")
# elif y>=x and y>=z:
#     print (y,"is greater")
# else:
#     print (z,"is greater")

 #5
#  age=int(input("Enter your age:"))
#  if age>18:
#      print("You are eligible for voting:",age)
#  else:
# print("You are not eligible for vote")

#6
# year=int(input("Enter your year:"))
# if year%4==0:
#     print("This year is leap year:",year)
# else:
# print("This year is not a leap year")

    #7
# Amount=int(input("Enter your amount:"))
# if Amount >=5000:
#     discount=Amount*0.20
# elif Amount >=2000:
#     discount=Amount*0.10
# elif Amount>=1000:
#     discount=Amount*0.05
# else:
#     discount=0
#     print("Discount:",discount)
#     print("Your final amount is",Amount - discount)

    #8
num=int(input("Enter your number:"))
if num%3==0:
    print("The number",num,"is multiple of 3")
else:
    print("The number",num,"is not a multiple of 3")

#9
a=int(input("Enter your number:"))
if a<10:
    print("The number",a,"is single digit")
elif a<99:
    print("The number",a,"is double digit")
elif a<999:
    print("The number",a,"is triple digit")
else:
    print("The number",a,"is quadruple")

#10
correctpassword = "Password_234"
password= input("Enter your password:")
if password == correctpassword:
    print("Password is correct")
else:
    print("Password is incorrect")
