# Problem 3: Sum, Difference, Product, Division and Modulo

A, B = map(int, input().split())

print(A + B)
print(A - B)
print(A * B)
if A<0 or B<0:
    print((abs(A) // abs(B))*-1)
else:
    print(A//B)

if A<0 or B<0:
    print((abs(A) % abs(B))*-1)
else:
    print(A%B)
