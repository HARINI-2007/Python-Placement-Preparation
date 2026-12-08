n=input()
u=l=d=s=0
for i in n:
  if i.isupper():
    u+=1
  elif i.islower():
    l+=1
  elif i.isdigit():
    d+=1
  else:
    s+=1
print(u)
print(l)
print(d)
print(s)
