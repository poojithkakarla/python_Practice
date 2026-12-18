text="apple banana mango"
print(text.split())#['apple', 'banana', 'mango']

text="apple banana mango"
print(text.rsplit())#['apple', 'banana', 'mango']

text="apple banana mango"
print(text.rsplit(",",1))

text="apple\nbanana\nmango"
print(text.splitlines())

words=["hello","python","world"]
result="-".join(words)
print(result)

txt = "I could eat bananas all day"
x = txt.partition("apples")
print(x)

txt = "I could eat bananas all day"
x = txt.partition("bananas")
print(x)

txt = "Thank you for the music\nWelcome to the jungle"
x = txt.splitlines()
print(x)

txt = "I could eat bananas all day, bananas are my favorite fruit"
x = txt.rpartition("bananas")
print(x)

txt = "I could eat bananas all day, bananas are my favorite fruit"
x = txt.rpartition("apples")
print(x)

