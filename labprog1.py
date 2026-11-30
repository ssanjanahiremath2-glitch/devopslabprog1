print("Customer Purchase Details")

p1 = input("Enter product 1: ")
price1 = float(input("Enter price: "))

p2 = input("Enter product 2: ")
price2 = float(input("Enter price: "))

p3 = input("Enter product 3: ")
price3 = float(input("Enter price: "))

p4 = input("Enter product 4 (Bluetooth Speaker): ")
price4 = float(input("Enter price: "))

p5 = input("enter product 5:")
price5 = float(input("enter price:"))

total = price1 + price2 + price3 + price4 + price5

print("\nPurchased Products:")
print(p1, price1)
print(p2, price2)
print(p3, price3)
print(p4, price4)
print(p5, price5)

print("Total Purchase Amount:", total)
