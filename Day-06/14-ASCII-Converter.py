t=int(input())
for i in range(t):
    op=input()
    s=input()
    if op=="ENCODE":
        for i in s:
            print(ord(i),end=" ")
        print()
    else:
        for i in s.split():
            r=int(i)
            print(chr(r),end="")
        print()
