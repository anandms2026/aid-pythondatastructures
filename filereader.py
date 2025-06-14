filename = input("enter the file name: ")
try:
    fh = open(filename)
except:
    print("Enter the valid file name")
    quit()
count=0
totalsum = 0
for line in fh:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue
    line = line.rstrip()
    index = line.find(":")
    totalsum = totalsum+float(line[index+1:])
    count = count+1

print("AVG IS",totalsum/count)