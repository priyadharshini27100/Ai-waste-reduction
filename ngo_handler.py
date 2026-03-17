def notify_ngo(location, food, leftover):

    ngos = {
        "Chennai": ["Akshaya Trust", "No Food Waste"],
        "Bangalore": ["Robin Hood Army"],
        "Hyderabad": ["Feeding India"]
    }

    if leftover > 40:

        if location in ngos:

            print("\n⚠ Large leftover detected!")

            print("Food:", food)
            print("Leftover Quantity:", leftover)

            print("\nNearby NGOs notified:")

            for ngo in ngos[location]:
                print("-", ngo)

            print("\nNGO will collect the food.")

        else:
            print("No NGO available in this location")

    else:
        print("Food will be sold to customers.")