##4.SEARCH & FIND METHODS
##1.find
##2.rfind
##3.index
##4.count
##5.slicing

####print("hello".find("o"))4
##print("hello".find('l'))2
##print("hello".rfind('l'))3
##print("hello".index('o'))4
##print("hello".rindex('h'))0
##print("banana".count('a'))3
##----------------------------------------------------

##5.string testing methods
##print("python".startswith("p"))
##print("python".startswith("P"))
##print("hello".endswith("lo"))
##print("hello".endswith("on"))
##print("hello".isalpha())
##print("hello".isupper())
##print("HELLO".islower())
##print("hello".isalnum())
##print("hello1234".isalnum())
##print("Hello World".istitle())
##print("variable".isidentifier())
##print("1234".isdigit())
##print("a=12".isidentifier())
##output:True
##False
##True
##False
##True
##False
##False
##True
##True
##True
##True
##True
##False
##----------------------------------------------------------

##6.Replace&modify methods:
##-------------------------------
##replace()
##maketrans()
##Translate()

##print("hello".replace("l","p"))heppo

##text="python@123#"
##a=str.maketrans("","","@#")
##r=text.translate(a)
##print(r)python123

##text="hello@123#"
##a=str.maketrans("hello","12334",'@#')
##r=text.translate(a)
##print(r)12334123



##------------------------------------------------->
7.whitespace&trimming method
1.strip()
2.lstrip()
3.rstrip()
print("-----hello".lstrip())
print("------hello".lstrip('-'))
print("hello-------".rstrip('-'))
-----hello
hello
hello



























