count=0
name = input("Enter file:")
lst = list()
if len(name) < 1:
    name = "mobi.txt"
try:
    handle = open(name)
except:
    print("Enter Valid Filename")
    quit()
hour_counts = {}
for line in handle:
    line = line.rstrip()
    if line == "":continue
    #print(line)

    if line.startswith("From "):
        count = count + 1
        # print(count)

        time = line.split()[5]
        # print(time)
        # time = line.split()[5]
        time = time.split(":")
        # print(time)
        hour = time[0]
        print(hour)
        hour_counts[hour] = hour_counts.get(hour,0)+1

        # mydict[hour] = mydict.get(hour,0)+1
        # # print(mydict.items())
sorted_hour_tuples = sorted(hour_counts.items())
print(sorted_hour_tuples)