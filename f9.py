#output formatting
#------------------

#Name="poojitha"
#age=19
#marks=345.890
#print("My name is",Name,"age is",age,"and marks are ",marks)

#---->using sep=""
#print("12","12","2026",sep="-")#12-12-2026

#---->using end=""
#print("poojitha","likhitha",end=" ")
#print("hello",end=" ")
#print("world",end=" ")
#print("Welcome")
#print("hello",end=" ")
#print("world")
#print("Welcome")

#\t--->tabspace
#print("poojitha\tkakarla")#poojitha   kakarla
#print("hello\tpython")

#--->\n--->newline
#print("poojitha\nkakarla")

#---> f-string
#name="pooji"
#age=22
#print(f"name is:{name} and age is:{age}")


#---->modular formatting
#name="srinu"
#age=50
#marks=234.7898
#print("name:%s,age=%d,marks=%.1f"%(name,age,marks))

#name=input("enter the name:")
#age=int(input("enter the age:"))
#marks=float(input("Enter the marks:"))
#print("name:%s,age=%d,marks:%.2f"%(name,age,marks))

#-----> Formatting string
name=input("enter the name:")
age=int(input("enter the age:"))
marks=float(input("Enter the marks:"))
print("name:{},age={},marks:{:.2f}".format(name,age,marks))



