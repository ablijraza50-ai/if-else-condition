
# Electricity Rate Calculator

# Step 1: Get customer information
name = input("Enter customer name: ")

units = int(input("Enter electricity units: "))

# Step 2: Determine rate per unit
if units <= 100:
    rate = 10

elif units <= 200:
    rate = 15

elif units <= 300:
    rate = 20

else:
    rate = 25

# Step 3: Display the result
print("\nCustomer Name:", name)
print("Units Consumed:", units)
print("Rate Per Unit: Rs.", rate)
