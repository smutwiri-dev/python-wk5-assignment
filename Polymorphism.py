
class Car:
    def move(self):
        print("Driving ")

class Plane:
    def move(self):
        print("Flying ")

class Boat:
    def move(self):
        print("Sailing ")

# create a list of different vehicles
vehicles = [Car(), Plane(), Boat()]

# call move() for each vehicle
for v in vehicles:
    v.move()
