name=input("Enter driver name: ")
distance=float(input("Enter distance(km): "))
FuelConsuption=float(input("Enter fuel consumption (L/100km): "))
FuelPrice=float(input("Enter fuel price (KZT/L): "))

litres_needed=(distance*FuelConsuption)/100
fuel_cost=litres_needed*FuelPrice
cost_per_km=fuel_cost/distance

text="ROAD TRIP SUMMARY"
print("="*30)
print(text.center(30))
print("="*30)
print("Driver: "+name)
print("Distance: ", distance ," km")
print("Consumption: ", FuelConsuption , " L/100km")
print("Fuel Price: ",FuelPrice , " KZT/L")
print("-"*30)
print("Litres needed: ", litres_needed," L")
print("Fuel cost: ",fuel_cost," KZT")
print("Cost per km: ",cost_per_km," KZT")
print("="*30)
print("Trip longer than 300 km: ", distance>300)
print("Fuel cost above 5000 KZT: ", fuel_cost>5000)


