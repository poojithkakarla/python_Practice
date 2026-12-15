#operatores
#1.arthematice operators
a=10
b=5
print(a+b)#15
print(a-b)#5
print(a*b)#50
print(a/b)#2.0
print(a//b)#2
print(a%b)#0
print(a**b)#100000

#Assignment operators
a=5
a+=5
print(a)
b=5
b-=3
print(b)
c=10
c*=10
print(c)
d=10
d/=2
print(d)
e=10
e//=2
print(e)
f=2
f**=2
print(f)
f=10
f%=2
print(f)

#comparison opreator
age=18
print(age==18)#True
print(age!=18)#False
age=20
print(age>18)#True
age=18
print(age>=18)#True
print(age<=18)#True
age=17
print(age>=18)#False
print(age<=18)#True

#Logical operators[and,or,not]

age=18
has_secured=True
print(age and has_secured)#True
print(age or has_secured)#18
print(age>=20 or has_secured)#True
print(age>=20 and has_secured)#false
print(not has_secured)#false

#Membership operator[in,notin]
a=["pooji","srinu","liki"]
print("pooji" in a)#True
print("jyothi" in a)#false
print("srinu" not in a)#false

#Identity Operator[is,notis]
a=[10.20]
b=[10.20]
c=a
print(a==b)
print(a is b)
print(a is not c)
print(a is c)








