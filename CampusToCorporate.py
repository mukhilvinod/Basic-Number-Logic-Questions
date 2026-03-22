#1.	Write a program to check whether a number is even or odd.

#if else
# num=int(input("enter a number:"))
# if num%2==0:
#     print(num,": is even")
# else:
#     print(num,": is odd")

#for loop

# limit=int(input("enter a range:"))
# for i in range(1,limit+1):
#     if i%2==0:
#         print("even=",i)
#     else:
#         print('odd=',i)

#function

# def evenOdd(a):
#     if a%2==0:
#         return "even"
#     else:
#         return "odd"
# num=int(input('enter a number:'))
# print(evenOdd(num))

#Oops
# class evenOdd:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         if self.num %2==0:
#             return "even"
#         else:
#             return "odd"
# obj1=evenOdd(5)
# print(obj1.result())



#2.	Write a program to check whether a number is prime or not

#if else
# num=int(input("enter a number:"))
# if num>1:
#     flag=True
#     for i in range(2,num):
#         if num%2==0:
#             print("Not prime")
#             flag=False
#             break
#     if flag==True:
#         print("Prime")
# else:
#     print("Not prime")


#for loop
# num=int(input("enter a range:"))
# for i in range(1,num+1):
#     count=0
#     for j in range(1,i+1):
#         if i%j==0:
#             count+=1
#     if count==2:
#         print(i,": prime")

#function

# def prime(num):
#     if num>2:
#         flag=True
#         for i in range(2,num):
#             if num%i==0:
#                 flag = False
#                 return "Not prime"
#         if flag == True:
#             return "Prime"
#     else:
#         return "Not Prime"
# r=int(input("enter a nuber:"))
# print(prime(r))


#Oops

# class Prime:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         for i in range(1,self.num+1):
#             count=0
#             for j in range(1,i+1):
#                 if i%j==0:
#                     count+=1
#             if count==2:
#                 print(i,"is prime")
# obj=Prime(7)
# obj.result()


# 3.	Write a program to find the factorial of a number.

#if else
# num=int(input("enter a number:"))
# if num>0:
#     sum = 1
#     while num>0:
#         sum*=num
#         num-=1
#     print(sum)
# else:
#     print("invalid")


#forloop

# num=int(input("enter a number:"))
# for i in range(1,num+1):
#     sum=1
#     for j in range(1,i+1):
#         sum*=j
#     print("fact of",i,'is',sum)


#function

# def factorial(num):
#     mul=1
#     while num>0:
#         mul*=num
#         num-=1
#     return mul
# print(factorial(5))

#Oops

# class factorial:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         for i in range(1,self.num+1):
#             mul=1
#             for j in range(1,i+1):
#                 mul*=j
#             print(i,"'s factorial is",mul)
# obj1=factorial(5)
# obj1.result()


#4.	Write a program to check whether a number is a palindrome (e.g., 121).

#if else
# num=101
# temp=num
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num//=10
# if temp==rev:
#     print("It is palindrom")
# else:
#     print("Not palindrome")


#forloop

# num=int(input("enter a number"))
# tem=num
# rev=''
# for i in str(num):
#     rev=i+rev
# if str(tem)==rev:
#     print("palindrome")
# else:
#     print("not palindrom")


#function

# def palindrome(num):
#     temp=num
#     rev=0
#     while num>0:
#         rem=num%10
#         rev=rev*10+rem
#         num//=10
#     if temp==rev:
#         return "palindrome"
#     else:
#         return "Not"
# print(palindrome(122))

#Oops

# class palindrome:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         temp=self.num
#         rev=0
#         while self.num>0:
#             rem=self.num%10
#             rev=rev*10+rem
#             self.num//=10
#         if temp==rev:
#             return "Yes"
#         else:
#             return "No"
# print(palindrome(121).result())

#5.	Write a program to find the sum of digits of a number.

#if else
# num=int(input("enter a number:"))
# if num>0:
#     sum=0
#     while num>0:
#         rem=num%10
#         sum+=rem
#         num//=10
#     print(sum)
# else:
#     print("invalid sum")


#for loop

# num=int(input("enter a number:"))
# sum=0
# for i in str(num):
#     sum+=int(i)
# print(sum)


#function

# def sumofdigits(num):
#     sum=0
#     while num>0:
#         rem=num%10
#         sum+=rem
#         num//=10
#     return sum
# print(sumofdigits(2))


#Oops

# class sumofdigits:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         sum=0
#         while self.num>0:
#             rem=self.num%10
#             sum=sum+rem
#             self.num//=10
#         return sum
# print(sumofdigits(12).result())




#6.	Write a program to check whether a number is an Armstrong number (e.g., 153).

#ifelse
# num=1635
# length=len(str(num))
# tem=num
# if num>0:
#     am=0
#     while num>0:
#         rem=num%10
#         am=am+rem**length
#         num//=10
#     if tem==am:
#         print("it is an Amrstrong number")
#     else:
#         print("Not an Amrstrong number")
# else:
#     print("invalid input")


#forloop
# num=9474
# leg=len(str(num))
# am=0
# for i in str(num):
#     am+=int(i)**leg
# print(am)
# if num==am:
#     print("it is amstrong")
# else:
#     print("Not amstrong")


#function

# def amstrong(num):
#     tem=num
#     am=0
#     while num>0:
#         rem=num%10
#         am+=rem**3
#         num//=10
#     if am==tem:
#         return 'it is'
#     else:
#         return 'its not it'
# print(amstrong(153))



#Oops

# class amstrong:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         tem=self.num
#         lg=len(str(self.num))
#         am=0
#         while self.num>0:
#             rem=self.num%10
#             am+=rem**lg
#             self.num//=10
#         if tem==am:
#             return "Yes"
#         else:
#             return 'No'
# print(amstrong(154).result())


#7.	Write a program to reverse a number.

#if else

# num=10
# if num<10:
#     print("single digit")
# else:
#     print(str(num)[::-1])



#forloop

# num=123
# rev=""
# for i in str(num):
#     rev=i+rev
# print(rev)


#function

# def reverse(num):
#     rev=0
#     while num>0:
#         digit=num%10
#         rev=rev*10+digit
#         num//=10
#     return rev
# print(reverse(102))


#Oops

# class reverse:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         nums=self.num
#         rev=0
#         while nums>0:
#             digit=nums%10
#             rev=rev*10+digit
#             nums//=10
#         return rev
# print(reverse(123).result())



#8.	Write a program to find the largest among three numbers.

#if else
# a=int(input("enter the frist number:"))
# b=int(input("enter the second number:"))
# c=int(input("enter the third number:"))
# if a> b and a>c:
#     print(a,"is greater")
# elif b>a and b>c:
#     print(b,'is greater')
# else:
#     print(c,'is greater')


#forloop

# list=[1,2,100,3,4,5,5]
# l=0
# for i in list:
#     if i>l:
#         l=i
# print(l)


#function

# def largest(a,b,c):
#     list=[a,b,c]
#     return max(list)
# print(largest(1,2,3))


#Oops
# class largest:
#     def __init__(self,a,b,c):
#         self.a=a
#         self.b=b
#         self.c=c
#     def result(self):
#         list=[self.a,self.b,self.c]
#         return max(list)
# print(largest(1,100,2).result())

#9.	Write a program to generate the Fibonacci series up to N terms.

#if else
# num=int(input("enter a number:"))
# if num<=0:
#     print("invalid")
# else:
#     a=0
#     b=1
#     for i in range(1,num+1):
#         print(a,end=" ")
#         c=a+b
#         a=b
#         b=c

#forloop

# num=7
# a=0
# b=1
# for i in range(num):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c


#function

# def fib(num):
#     a=0
#     b=1
#     while num>0:
#         print(a,end=" ")
#         c=a+b
#         a=b
#         b=c
#         num-=1
# fib(6)


#Oops

# class fib:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         a=0
#         b=1
#         for i in range(self.num):
#             print(a,end=" ")
#             c=a+b
#             a=b
#             b=c
# fib(5).result()


#10.	Write a program to count the number of digits in a number.

#ifelse
# num=35446
#
# if num<=0:
#     print("invalid")
# else:
#     count = 0
#     for i in str(num):
#         count+=1
#     print(count)


#forloop

# num=123
# cout=0
# for i in str(num):
#     cout+=1
# print(cout)



#function
# def digit(num):
#     return len(str(num))
# print(digit(1231111111))


#Oops
# class digit:
#     def __init__(self,num):
#         self.num=num
#     def result(self):
#         return len(str(self.num))
# print(digit(12345).result())


