def calculate_fare(distance):
    base_fare = 50
    distance_fare = 10 * distance
    return base_fare + distance_fare

trips = eval(input("trips = "))

total = 0
for i, d in enumerate(trips, start=1):
    fare = calculate_fare(d)
    print("Trip", i, ":", "$" + str(fare))
    total += fare

print("Total Fare:", "$" + str(total))
