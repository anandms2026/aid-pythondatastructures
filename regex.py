import re
x= 'My 2 fav number are 19 and 425'
y = re.findall('[0-9]+',x)
print(y)
y = re.findall('[AEIOU]+',x)
print(y)


s= 'From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008'
#Greedy regex
y = re.findall('\S+?@\S+',s)
print(y)


x = 'From: Using the : character'
y = re.findall('^F.+:', x)
print(y)