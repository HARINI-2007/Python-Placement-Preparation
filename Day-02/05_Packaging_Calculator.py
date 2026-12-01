# Problem 5: Packaging Calculator
# Find the minimum number of boxes required.

items = int(input())
capacity = int(input())

quotient = items // capacity
remainder = items % capacity

if remainder != 0:
    quotient += 1

print(quotient)
