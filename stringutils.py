# x = 'From marquard@uct.ac.za'
# #print(x[8])
# print(x[14:17])
#
# for letter in 'banana' :
#     print(letter)
#
#
#
#
# data = '    From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008   '
# print(data.strip())
# pos = data.find('.')
# print(pos)
# print(data[pos:pos+3])


text = "X-DSPAM-Confidence:    0.8475"
post = text.find('0')
print(float(text[post:post+8]))