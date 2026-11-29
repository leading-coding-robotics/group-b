from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
#motors
left_motor = Motor(Port.B)
right_motor = Motor(Port.D)
#sensors
left_sensor = ColorSensor(Port.A)
right_sensor = ColorSensor(Port.C)
#wings
wings = Motor(Port.E, Direction.COUNTERCLOCKWISE)
#setting robot
robot = DriveBase(

    left_motor,
    right_motor,
    wheel_diameter= 56,
    axle_track=112
)
#robot settings(you can change this if you want)
robot.settings(
    straight_speed= 450,
    straight_acceleration= 600,
    turn_acceleration= 300,
    turn_rate= 250  
)    

def extend wings(speed, time):
    wings.run(speed)
    wait(time)
    wings.stop

def recrtact wings(speed, time):
    wings.run(-speed)
    wait(time)
    wings.stop
    

#functions you can use: 

#drives 500mm, robot.straight(500)
 
#turns robot 90 degrees, robot.turn(90)

#turn gyro on, robot.use_gyro(True)

#turn gyro off, robot.use_gyro(False)

#makes robot drive infinitly, robot.drive(variable, 0)

#detects a colour, sensor.color()

#measures reflected light, sensor.reflection()

#measures surrouding light, sensor.ambient()

#measures hsv, sensor.hsv()
