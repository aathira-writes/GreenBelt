# Class 1: Lab 2
"""
This program's goal is to fly a Tello Drone across 3 (or more) tables in a single run.
In this example the tables are about 4ft (120 cm) apart. In your situation the
tables might be of a different distance apart from on another.

note, the drone will also fly back from table 3 to table 1.
"""

# Drone (easyTello) boilerplate code.
from easytello import tello
myDrone = tello.Tello()

# Take off from table 1 and land on table 2
myDrone.takeoff()
myDrone.up(15)
myDrone.forward(110)
myDrone.land()

# Fly from table 2 to table 3
myDrone.takeoff()
myDrone.up(15)
myDrone.forward(110)
myDrone.land()

# Fly from table 3 to table 2
myDrone.takeoff()
myDrone.cw(180)
myDrone.up(15)
myDrone.forward(110)
myDrone.land()

# Fly from table 2 to table 1
myDrone.takeoff()
myDrone.up(15)
myDrone.forward(110)
myDrone.land()


