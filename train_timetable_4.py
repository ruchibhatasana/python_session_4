
routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 530, True),
    ("Girnar Superfast", "Rajkot", "Ahmedabad", "07:15", 215, True),
    ("Ganga Express", "Delhi", "Varanasi", "09:45", 780, False),
    ("Royal Gujarat Express", "Surat", "Jaipur", "11:30", 920, True),
    ("Deccan Star", "Mumbai", "Pune", "14:00", 192, False),
    ("Coastal Explorer", "Chennai", "Bengaluru", "18:20", 350, True)
)

def reschedule(routes, index, new_time):

    if index < 0 or index >= len(routes):
        print("Invalid route number")
        return routes

    route_list = list(routes)

    selected_route = list(route_list[index])

    selected_route[3] = new_time

    route_list[index] = tuple(selected_route)

    new_routes = tuple(route_list)

    return new_routes

def fare(route):

    train_name, from_city, to_city, departure, distance, ac = route

    if ac:
        amount = distance * 2.10
    else:
        amount = distance * 1.20

    return round(amount, 2)

print("========== TRAIN TIMETABLE ==========")

for route in routes:
    print(route)
print("\n========== TRAIN FARE TABLE ==========")

print("Train Name\t\tFrom\t\tTo\t\tFare")
print("----------------------------------------------------------")

for route in routes:

    train_name = route[0]
    from_city = route[1]
    to_city = route[2]

    ticket_fare = fare(route)

    print(train_name, "\t", from_city, "\t",
          to_city, "\t", "₹", ticket_fare)


print("\n========== RESCHEDULE TEST: INDEX 2 ==========")

new_routes = reschedule(routes, 2, "10:30")

print("Old Routes:")
print(routes)

print("\nNew Routes:")
print(new_routes)

print("\n========== RESCHEDULE TEST: INDEX 8 ==========")

invalid_routes = reschedule(routes, 8, "12:00")

print("Returned Routes:")
print(invalid_routes)


# OUTPUT:
#
# TRAIN FARE TABLE
# Sabarmati Express       Ahmedabad    Mumbai       ₹ 1113.0
# Girnar Superfast        Rajkot       Ahmedabad    ₹ 451.5
# Ganga Express           Delhi        Varanasi     ₹ 936.0
# Royal Gujarat Express   Surat        Jaipur       ₹ 1932.0
# Deccan Star             Mumbai       Pune         ₹ 230.4
# Coastal Explorer        Chennai      Bengaluru    ₹ 735.0
#
# RESCHEDULE TEST: INDEX 2
# Old Routes:
# ('Sabarmati Express', 'Ahmedabad', 'Mumbai', '06:30', 530, True)
# ('Girnar Superfast', 'Rajkot', 'Ahmedabad', '07:15', 215, True)
# ('Ganga Express', 'Delhi', 'Varanasi', '09:45', 780, False)
# ('Royal Gujarat Express', 'Surat', 'Jaipur', '11:30', 920, True)
# ('Deccan Star', 'Mumbai', 'Pune', '14:00', 192, False)
# ('Coastal Explorer', 'Chennai', 'Bengaluru', '18:20', 350, True)
#
# New Routes:
# ('Sabarmati Express', 'Ahmedabad', 'Mumbai', '06:30', 530, True)
# ('Girnar Superfast', 'Rajkot', 'Ahmedabad', '07:15', 215, True)
# ('Ganga Express', 'Delhi', 'Varanasi', '10:30', 780, False)
# ('Royal Gujarat Express', 'Surat', 'Jaipur', '11:30', 920, True)
# ('Deccan Star', 'Mumbai', 'Pune', '14:00', 192, False)
# ('Coastal Explorer', 'Chennai', 'Bengaluru', '18:20', 350, True)
#
# RESCHEDULE TEST: INDEX 8
# Invalid route number
# Returned Routes: Original routes unchanged
