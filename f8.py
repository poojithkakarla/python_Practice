#bitwise operator
#1.'&'
a=10#1010
b=5#0101
print(a&b)#0000-->0
a=18#10010
b=12#01100
print(a&b)#0000-->0
a=23#10111
b=15#01111
print(a&b)#00111-->7
a=10#1010
b=11#1011
print(a&b)#1010-->10
#2.'|'
a=15#1111
b=14#1110
print(a|b)#1111-->15
a=23#10111
b=15#01111
print(a|b)#11111-->31
#3.'^'
a=23#10111
b=15#01111
print(a^b)#11000-->23
a=14#1110
b=15#1111
print(a^b)#0001
#4.'~'
a=23#-(23+1)
print(~a)#-24
a=14#-(14+1)
print(~a)#-15
#5.<<
a=24#24*2^4
print(a<<4)#24*16=384
a=13#13*2^2
print(a<<2)#13*4=52
#6.>>
a=21#21/2^2-->5.25
print(a>>2)#5floor division
a=12#12/3^3-->1.333
print(a>>3)#1

#--------------------------------->
#Input formatting
#-->string input
#a=input("Enter the number")
#print(a)
#-->integer input
#a=int(input("enter the number"))
#print(a)
#-->float input
#a=float(input("Enter the number:"))
#print(a)
#----------------------------------->

#-->split
#a=input("Enter the number:").split()
#print(a)

#--->map
#a=list(map(int,input("Enter the number:").split()))
#print(a)-->[10,20,30]

#a=tuple(map(int,input("Enter the number:").split()))
#print(a)--->(10,20,30,40)

#a=set(map(int,input("Enter thenumber:").split()))
#print(a)-->{10,20,30,40}






