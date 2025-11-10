# Works without integration
# Retraction doesn't like being tested with 25 duty cycle

import time
import RPi.GPIO as GPIO

IN3 = 15 # Pin for IN3 of Driver
IN4 = 16 # Pin for IN4 of Driver
ENB = 18 # Pin for ENB of Driver which needs to be a PWM pin

GPIO.setmode(GPIO.BOARD)
GPIO.setup(IN3, GPIO.OUT)
GPIO.setup(IN4, GPIO.OUT)
GPIO.setup(ENB, GPIO.OUT)

pwm = GPIO.PWM(ENB, 1000) # Set frequency to 1kHz
pwm.start(0)

def Extension(Speed,Time): # Controls the extension of the arm so lowering it
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.HIGH)
    pwm.ChangeDutyCycle(Speed)
    time.sleep(Time)
    pwm.ChangeDutyCycle(0) # Stop the motor
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.LOW)

def Retraction(Speed,Time): # Controls the retraction of the arm so raising it
    GPIO.output(IN3, GPIO.HIGH)
    GPIO.output(IN4, GPIO.LOW)
    pwm.ChangeDutyCycle(Speed)
    time.sleep(Time)
    pwm.ChangeDutyCycle(0) # Stop the motor
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.LOW)

def Stop(): # Stops the motor
    pwm.ChangeDutyCycle(0)
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.LOW)

try:
    print("Bringing Actuator Home")
    Retraction(100, 10) # Retract at full speed for 10 seconds to home position

    print("Testing motor outputs...")
    Extension(100, 2)
    Retraction(100, 2)
    Stop()

    while True:
        command = input("1,2,3,4 (extend/retract/stop/exit): ")
        if command == "1":
            speed = int(input("Enter speed (0-100): "))
            duration = float(input("Enter time in seconds: "))
            Extension(speed, duration)
        elif command == "2":
            speed = int(input("Enter speed (0-100): "))
            duration = float(input("Enter time in seconds: "))
            Retraction(speed, duration)
        elif command == "3":
            Stop()
        elif command == "4":
            break
        else:
            print("Invalid command. Please try again.")

finally:
    pwm.stop()
    GPIO.cleanup()