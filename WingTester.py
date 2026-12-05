from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

wings = Motor(Port.E, Direction.COUNTERCLOCKWISE)

def extendWings(rotation, time):
    wings.run(rotation)
    wait(time)
    wings.stop

def rectractWings(rotation, time):
    wings.run(-rotation)
    wait(time)
    wings.stop

extendWings(24000, 5000)
rectractWings(24000,5000)
