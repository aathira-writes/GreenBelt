"""
Class 4:
Lab 4:
Making shapes using the drone and automation
lvl #1 - Square
lvl #2 - Triangle
lvl #3 - Rectangle
lvl #4 - Star
lvl #5 - Circle

Notice: Each shape is commented out. Remove one, or all commented blocks
        to execute the shapes you would like to see.
"""
from easytello import tello
from time import sleep


myDrone = tello.Tello()
myDrone.takeoff()

"""
# lvl #1 - Square 
for i in range(4):
    myDrone.forward(25)
    myDrone.cw(90)
"""

"""
# lvl #2 - Triangle
for side in range(3):
    myDrone.forward(30)
    myDrone.cw(60)
"""

"""
# lvl #3 - Rectangle
for i in range(4):
    if i % 2 == 0:
        myDrone.forward(35)
    else:
        myDrone.forward(20)
    myDrone.cw(90)
"""

"""
# lvl #4 - Star
for side in range(5):
    myDrone.forward(100)
    myDrone.cw(144)
"""


"""
# lvl #5 - Circle
for _ in range(360):
    myDrone.cw(1)
    myDrone.forward(20)
"""