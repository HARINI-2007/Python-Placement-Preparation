n=input()
v=c=0
vl=['a','e','i','o','u']
for i in n:
    if i.isalpha():
        if i.lower() in vl:
            v+=1
        else:
            c+=1
print(v,c)
