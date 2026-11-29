# Version 1.2.2
# Update log:
# 1.0.0: Start of program! Started as the debug_mode.py code from connoryan's Github repository
# 1.1.0: Added the sensors and motor ports once robot construction was finished.
# 1.1.1: Fixed our port connections. We got the motor ports and sensor ports the wrong way around.
# 1.2.0: Finally realised that the code was built for controller usage. Made it autonomous. Copied from mission_2.py
# 1.2.1: Added action codes to increase labelling efficiency.
# 1.2.2: Added slight touching up from connoryan's Github repository (Mission_2.py). Finally remembered to import PrimeHub!
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

left = Motor(port=Port.B, positive_direction=Direction.COUNTERCLOCKWISE)
right = Motor(port=Port.D, positive_direction=Direction.CLOCKWISE)
robot = DriveBase(left_motor=left, right_motor=right, wheel_diameter=56, axle_track=120)
robot.use_gyro(True)

arm = Motor(port=Port.E, positive_direction=Direction.COUNTERCLOCKWISE)

left_sensor = ColorSensor(port=Port.A)
right_sensor = ColorSensor(port=Port.C)

ARM_SPEED = 1000
KP = 2
SPEED = 100
BLACK_THRESHOLD = 30

def stretch_arm():
    arm.run_target(ARM_SPEED, 22000)

def half_stretch_arm():
    arm.run_target(ARM_SPEED, 14000)

def retract_arm():
    arm.run_target(ARM_SPEED, -3000)

def reset_arm():
    arm.run_target(ARM_SPEED, 0)

def line_following(speed=SPEED, kp=KP):
    error = left_sensor.reflection() - right_sensor.reflection()
    correction = error * kp
    robot.drive(speed, correction)

def move_target_zero(duration_ms, speed=SPEED, kp=2):
    timer = StopWatch()

    while timer.time() < duration_ms:
        error = -hub.imu.heading()
        correction = error * kp

        robot.drive(speed, correction)
        wait(10)

def starting():
    arm.reset_angle()

    wait(1000)
    hub.imu.reset_heading(0)
    robot.settings(straight_speed=SPEED, turn_rate=80)

    while hub.imu.heading() > -52:
        robot.drive(SPEED, -45)
        wait(10)

    robot.straight(30)
    
    while right_sensor.reflection() > BLACK_THRESHOLD:
        robot.drive(SPEED, 0)
        wait(10)

    while hub.imu.heading() < -3:
        robot.drive(SPEED, 48)
        wait(10)

    robot.brake()
    stretch_arm()
    
def collect_patients():
    while not (left_sensor.reflection() < BLACK_THRESHOLD 
               and right_sensor.reflection() < BLACK_THRESHOLD):
        line_following()
        wait(10)

    robot.settings(straight_speed=SPEED, turn_rate=120)

    move_target_zero(3000, 200)
    # arm.run_target(ARM_SPEED, 8000)
    
    robot.straight(-15)
    # robot.turn(angle=-20, absolute=True)
    # robot.turn(angle=20, absolute=True)
    robot.drive(200, 0)
    wait(1000)
    robot.turn(angle=0, absolute=True)
    arm.run_target(ARM_SPEED, 8000)

def return_to_base():
    wait(500)
    robot.settings(straight_speed=SPEED, turn_rate=80)
    robot.turn(angle=0, absolute=True)
    # robot.straight(-200)
    # wait(500)
    half_stretch_arm()
    robot.straight(-470)

    robot.brake()
    
    retract_arm()
    robot.turn(-35, absolute=True)
    robot.straight(-550)
    reset_arm()

def main():
    starting()
    collect_patients()
    return_to_base()
    

main()
