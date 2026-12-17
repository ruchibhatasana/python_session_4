
routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 530, True),
    ("Girnar Superfast", "Rajkot", "Ahmedabad", "07:15", 215, True),
    ("Ganga Express", "Delhi", "Varanasi", "09:45", 780, False),
    ("Royal Gujarat Express", "Surat", "Jaipur", "11:30", 920, True),
    ("Deccan Star", "Mumbai", "Pune", "14:00", 192, False),
    ("Coastal Explorer", "Chennai", "Bengaluru", "18:20", 350, True)
)


print("========== ORIGINAL TIMETABLE ==========")

for route in routes:
    print(route)



def reschedule(routes, index, new_time):

    # Check whether index is valid
    if index < 0 or index >= len(routes):
        print("Invalid route number")
        return routes

    
    route_list = list(routes)

    
    selected_route = list(route_list[index])

   
    selected_route[3] = new_time

   
    route_list[index] = tuple(selected_route)

    new_routes = tuple(route_list)

    return new_routes
print("\n========== RESCHEDULING TRAIN ==========")

new_routes = reschedule(routes, 1, "08:30")

print("\n--- OLD ROUTES ---")
print(routes)

print("\n--- NEW ROUTES ---")
print(new_routes)

print("\n--- INVALID ROUTE TEST ---")
test_routes = reschedule(routes, 10, "12:00")
print(test_routes)
