import RPi.GPIO as GPIO
import time

Thumbpin = 1 #Pin numbers subject to change
Indexpin = 2
Middlepin = 3
Ringpin = 4
Pinkypin = 5
Wristpin = 6

def hand_setting(Pin,movement): # Hand servo controls
    GPIO.setmode(GPIO.BOARD)
    GPIO.setup(Pin, GPIO.OUT)
    pwm = GPIO.PWM(Pin, 50)  # 50Hz frequency
    pwm.start(0)

    if movement == "open":
        duty_cycle = 5 
    elif movement == "close":
        duty_cycle = 10
    elif movement == "grab":
        duty_cycle = 15
    elif movement == "in":
        duty_cycle = 2.5
    elif movement == "out":
        duty_cycle = 12.5
    else:
        duty_cycle = 7.5  # Neutral position

    pwm.ChangeDutyCycle(duty_cycle)
    
    time.sleep(1) # May need to be tweaked

    pwm.stop()
    GPIO.cleanup()

try:
    while True:
        movement # Some type of input
        
        #Hand Commands
        if (movement == "open"):
            hand_setting(Thumbpin, "open")
            hand_setting(Indexpin, "open")
            hand_setting(Middlepin, "open")
            hand_setting(Ringpin, "open")
            hand_setting(Pinkypin, "open")
            hand_setting(Wristpin,"out")
        elif (movement == "close"):
            hand_setting(Thumbpin, "close")
            hand_setting(Indexpin, "close")
            hand_setting(Middlepin, "close")
            hand_setting(Ringpin, "close")
            hand_setting(Pinkypin, "close")
        elif (movement == "grab"):
            hand_setting(Thumbpin, "grab")
            hand_setting(Indexpin, "grab")
            hand_setting(Middlepin, "grab")
            hand_setting(Ringpin, "grab")
            hand_setting(Pinkypin, "grab")
            hand_setting(Wristpin,"in")
        
        #Actuator commands
        if (movement == "up"):
            actuator_setting("up")
        elif (movement == "down"):
            actuator_setting("down")
    
except KeyboardInterrupt:
    print("Program interrupted by user.")
finally:
    GPIO.cleanup()
    print("GPIO cleaned up.")
