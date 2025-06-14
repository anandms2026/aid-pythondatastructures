stuff= dict()
stuff.update({'candy':3})
stuff.update({'candy2':4})
print(stuff.get('candy',-1))
stuff.get()
for key,value in stuff.items():
    print(key,value)