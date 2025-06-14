fname = input("Enter file name: ")
try:
    fh = open(fname)
except:
    print("Enter Valid Filename")
    quit()

lst = list()
for line in fh:
    line = line.rstrip()
    line.startswith()
    # print(line.rstrip())
    array = line.split()
    for word in array:
        # print(word)
        if word not in lst:
            lst.append(word)
lst.sort()
print(lst)