import time
import RPi.GPIO as GPIO

Servo = 32  # Pin connected to servo signal wire

GPIO.setmode(GPIO.BOARD)
GPIO.setup(Servo, GPIO.OUT)

pwm = GPIO.PWM(Servo, 50)  # 50 Hz for servo motor
pwm.start(0)

def set_angle(angle):
    """Move servo to specified angle (0–180°)."""
    duty = 2 + (angle / 18)  # Map 0–180° to 2–12% duty cyclee
    pwm.ChangeDutyCycle(duty)
    time.sleep(2)
    pwm.ChangeDutyCycle(0)  # Stop sending continuous signal (optional)

try:
    print("Enter angles between 0 and 180.")
    while True:
        cmd = input("Enter angle or 'exit': ")
        if cmd.lower() == 'exit':
            break
        try:
            angle = float(cmd)
            if 0 <= angle <= 180:
                set_angle(angle)
            else:
                print("Angle must be between 0 and 180.")
        except ValueError:
            print("Invalid input")

finally:
    pwm.stop()
    GPIO.cleanup()
