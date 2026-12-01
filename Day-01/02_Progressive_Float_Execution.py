# Problem 2: Progressive Float Execution
#
# Write a program that reads a floating-point number
# and prints successively rounded values, reducing
# the number of decimal places by one each step.

import struct
num=float(input())
num=struct.unpack('f',struct.pack('f',num))[0]
print(f"{num:.5f}")
print(f"{num:.4f}")
print(f"{num:.3f}")
print(f"{num:.2f}")
print(f"{num:.1f}")
print(f"{num:.0f}")
