# Class 3: Challenge - Refactor Class2:Lab1

# Drone (easyTello) boilerplate code.
from easytello import tello
myDrone = tello.Tello()

def tableHopper():
    myDrone.takeoff()
    myDrone.up(15)
    myDrone.forward(110)
    myDrone.land()

def turnAround():
    myDrone.takeoff()
    myDrone.cw(180)
    myDrone.land()


# Fly from table 1 to table 2
tableHopper()
# Fly from table 2 to table 3
tableHopper()
# Fly from table 3 to table 2
turnAround()
tableHopper()  # Bonus function to allow drone to... turn.. Around..
# Fly from table 2 to table 1
tableHopper()


