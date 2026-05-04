print("========== FUEL GAUGE SIMULATOR ==========")
driver_name = input("Enter a Driver name:")
vehicle_no = (input("Enter a Vechile num:"))
print(f"Welcome,{driver_name} ! Vehicle {vehicle_no} registered.")
tank_capacity = int(input("Enter Tank capacity(liters):"))
current_fuel = int(input("Enter Current fuel(liters):"))
fuel_per_cal = (current_fuel/tank_capacity)*100
print("Fuel percentage calculation:",fuel_per_cal)
print("--- Diagnostic Info ---")
print(f"Vechicle No Type:",type(vehicle_no),"Id no:",id(vehicle_no))
print(f"Capacity type:",type(tank_capacity),"Id no:",id(tank_capacity))
print(f"Current fuel:",type(current_fuel),"id no:",id(current_fuel))
print("--- Fuel Status ---")
no_of_blocks = 20
filled = ((fuel_per_cal/100)*no_of_blocks)
empty = no_of_blocks - filled
bar = ""
for i in range(no_of_blocks):
    if i < filled:
        bar +="█"
    else:
        bar +="░"
print(f"[{bar}] {fuel_per_cal}%")
if fuel_per_cal == 0:
    print("EMPTY")
    print("Tank is empty. Vehicle cannot start.")
elif 1 <= fuel_per_cal <= 15:
    print("CRITICAL")
    print("Refuel immediately!")
elif 16 <= fuel_per_cal <= 40:
    print("LOW")
    print("Low fuel. Please refuel soon.")
elif 41 <= fuel_per_cal <= 75:
    print("MEDIUM")
    print("Fuel level is adequate.")
elif 76 <= fuel_per_cal <= 99:
    print("HIGH")
    print("Fuel level is good.")
elif fuel_per_cal == 100:
    print("FULL")
    print("Tank is full.")
else:
    print("Invalid input")
print("=====================================")

   