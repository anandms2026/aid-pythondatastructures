fhandler = open("sample.txt",'r')
# print(fhandler)

read = fhandler.read()
print(read)

try:
    fhandler2 = open("sample.txt",'r')
except:
    quit()
# fhandler2.read()
count =0
for line in fhandler2:
    if line.startswith('Start'):
        count = count +1
print('Line Count',count)

fhandler3 = open("sample.txt",'r')
count1=0
for line in fhandler3:
    line = line.rstrip()
    count1 = count1 +1
print('Line count1',count1)



# fhandler2 = open("sample.txt")
# # print(fhandler2)
#
# # fhandler3 = open("sample3.txt")
# # print(fhandler3)