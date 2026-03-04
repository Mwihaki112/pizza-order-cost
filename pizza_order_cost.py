# This file calculates the total cost of a pizza order.


# Define the cost of a pizza
size =input("What size pizza do you want? (small, large): ").lower()


# Calculate the cost of the pizza based on the size
if size == "small":
    pizza_price = 8
elif size == "large":
    pizza_price = 12
else:
    print("Invalid size selected.")    

# Calculate distance to the delivery address
miles = float(input("How many miles away is the delivery address? "))

if miles <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (miles - 5) * 1

# calculate topping cost
toppings = int(input("How many toppings do you want? "))
topping_cost = toppings * 1

# Calculate total cost
total_cost = pizza_price + delivery_fee + topping_cost

# Print the total cost
print("\n--- Pizza Order Summary ---")
print(f"Pizza price: ${pizza_price:.2f}")
print(f"Delivery fee: ${delivery_fee:.2f}")
print(f"Topping cost: ${topping_cost:.2f}") 
print("----------------------------")
print(f"The total cost of your pizza order is: ${total_cost:.2f}")