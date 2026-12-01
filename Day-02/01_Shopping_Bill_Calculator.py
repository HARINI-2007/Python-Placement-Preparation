# Problem 1: Shopping Bill Calculator
# Calculate the total bill, higher price and lower price of two products.

product_1=int(input())
product_2=int(input())
print("Total:",product_1+product_2)
if(product_1>product_2):
    print("Max:",product_1)
    print("Min:",product_2)
else:
    print("Max:",product_2)
    print("Min:",product_1)
