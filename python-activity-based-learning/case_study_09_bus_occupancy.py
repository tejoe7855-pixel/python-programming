# Case Study 9: Bus Passenger Occupancy Simulation
# Bus capacity is 40; starts empty. Stop record: name, boarding, alighting.

capacity = 40
passengers = 0
stops = [
    ("Stop 1", 20, 0),
    ("Stop 2", 15, 5),
    ("Stop 3", 18, 3),
    ("Stop 4", 2, 10)
]

print("BUS OCCUPANCY REPORT")
for stop, boarding, alighting in stops:
    if boarding < 0 or alighting < 0 or alighting > passengers:
        print(stop, "- Invalid passenger counts")
        continue

    passengers = passengers - alighting + boarding
    status = "Capacity exceeded" if passengers > capacity else "Within capacity"
    print(f"{stop}: {passengers} passengers - {status}")
