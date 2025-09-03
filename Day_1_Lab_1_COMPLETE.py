# Class 1: Lab 1
# A program to have a drone fly around the classroom.
'''Note: this file is an example of a rect-shaped room of 16.5ft x 11.5ft.
        depending on the size of the room YOU are using, the values inserted
        into myDrone.forward() maybe different.
'''
# Drone (easyTello) boilerplate code.
from easytello import tello

myDrone = tello.Tello()

myDrone.takeoff()


# Fly to one end of the room and turn around
myDrone.forward(500)
myDrone.cw(180)

# Fly to the other side of the room (opposite wall) and turn around
myDrone.forward(500)
myDrone.forward(500)
myDrone.cw(180)

# Fly to the center of the room (start pos) and turn left
myDrone.forward(500)
myDrone.cw(90)

# Fly drone to new side of room and turn around
myDrone.forward(350)
myDrone.cw(180)

# Fly drone to the center of the room then to the other end of room and turn around
myDrone.forward(350)
myDrone.forward(350)
myDrone.cw(180)

# Fly back to the center of the room and land
myDrone.forward(350)
myDrone.land()