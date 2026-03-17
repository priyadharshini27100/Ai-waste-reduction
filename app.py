import pandas as pd

from surplus_detector import detect_surplus
from price_optimizer import get_discount
from location_matcher import find_by_location
from ngo_handler import notify_ngo


# Load dataset
data = pd.read_excel("C:/Users/karth/Downloads/food_surplus_data.xlsx")

# Detect leftover food
data = detect_surplus(data)

print("------ Smart Food Surplus Ordering System ------")

# Customer details
name = input("Enter your name: ")
phone = input("Enter phone number: ")
location = input("Enter your location: ")

# Find restaurants in location
location_data = find_by_location(data, location)

if location_data.empty:
    print("No restaurants available in this location")

else:

    restaurants = location_data["restaurant_name"].unique()

    print("\nAvailable Restaurants:\n")

    for i, r in enumerate(restaurants):
        print(i, "-", r)

    r_choice = int(input("\nSelect restaurant number: "))

    selected_restaurant = restaurants[r_choice]

    # Show menu for selected restaurant
    menu = location_data[location_data["restaurant_name"] == selected_restaurant]

    menu = menu.reset_index(drop=True)

    print("\nAvailable Menu:\n")

    for i, row in menu.iterrows():
        print(i, "-", row["menu_item"],
              "| Price:", row["price"],
              "| Leftover:", row["leftover"])

    food_choice = int(input("\nSelect food number: "))

    selected_food = menu.loc[food_choice]

    qty = int(input("Enter quantity: "))

    if qty > selected_food["leftover"]:
        print("Not enough quantity available")

    else:

        price = selected_food["price"]

        new_price, discount = get_discount(price, selected_food["leftover"])

        total = qty * new_price

        print("\n------ Order Summary ------")

        print("Customer:", name)
        print("Phone:", phone)

        print("Restaurant:", selected_food["restaurant_name"])
        print("Food:", selected_food["menu_item"])

        print("Original Price:", price)
        print("Discount:", int(discount * 100), "%")
        print("Price After Discount:", new_price)

        print("Quantity:", qty)
        print("Total Price:", total)

        print("\nOrder placed successfully!")

        # Notify NGO if surplus food is large
        notify_ngo(selected_food["location"],
                   selected_food["menu_item"],
                   selected_food["leftover"])