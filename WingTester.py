from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

wings = Motor(Port.E, Direction.COUNTERCLOCKWISE)

def extendWings(speed, time):
    wings.run(speed)
    wait(time)
    wings.stop

def rectractWings(speed, time):
    wings.run(-speed)
    wait(time)
    wings.stop

extendWings(1000, 3000)
rectractWings(1000,3000)
    
