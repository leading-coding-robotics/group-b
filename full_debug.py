# Version 1.1.1
# Update log:
# 1.0.0: Start of program! Started as the debug_mode.py code from connoryan's Github repository
# 1.1.0: Added the sensors and motor ports once robot construction was finished.
# 1.1.1: Fixed our port connections. We got the motor ports and sensor ports the wrong way around.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

left = Motor(Port.B, Direction.COUNTERCLOCKWISE)
right = Motor(Port.D)

sensor = ColorSensor(Port.A)
sensor = ColorSensor(Port.C)

arm = Motor(
    port=Port.E,
    positive_direction=Direction.COUNTERCLOCKWISE
)

ARM_SPEED = 1000
EXTENDED_ANGLE = 24000
RETRACTED_ANGLE = 0

previous_buttons = set()

while True:
    buttons = set(hub.buttons.pressed())

    if Button.RIGHT in buttons:
        arm.run(ARM_SPEED)

    elif Button.LEFT in buttons:
        arm.run(-ARM_SPEED)

    else:
        arm.stop()

    previous_buttons = buttons
    wait(20)
