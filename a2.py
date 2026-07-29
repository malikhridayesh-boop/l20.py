class Vechile:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage
modelx = Vechile(240, 18)
print("ModelX details:")
print("max_speed:", modelx.max_speed)
print("mileage:", modelx.mileage)
modely = Vechile(180, 24)
print("\nModelY details:")
print("max_speed:", modely.max_speed)
print("mileage:", modely.mileage)
