
routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 530, True),
    ("Girnar Superfast", "Rajkot", "Ahmedabad", "07:15", 215, True),
    ("Ganga Express", "Delhi", "Varanasi", "09:45", 780, False),
    ("Royal Gujarat Express", "Surat", "Jaipur", "11:30", 920, True),
    ("Deccan Star", "Mumbai", "Pune", "14:00", 192, False),
    ("Coastal Explorer", "Chennai", "Bengaluru", "18:20", 350, True)
)

print("========== TRAIN TIMETABLE ==========")

for route in routes:
    train_name, from_city, to_city, departure, distance, ac = route

    print("\nTrain Name:", train_name)
    print("Route:", from_city, "to", to_city)
    print("Departure:", departure)
    print("Distance:", distance, "km")

    if ac:
        print("AC Available: Yes")
    else:
        print("AC Available: No")

    print("-------------------------------------")
