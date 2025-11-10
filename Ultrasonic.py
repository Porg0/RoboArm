# Code for the ultrasonic sensor in the palm
# The echo pin is 5V output so voltage divide that down for Pi

import time
import asyncio # So the sensor runs asynchronously

trig = 11 # Pin for TRIG of Ultrasonic Sensor
echo = 12 # Pin for ECHO of Ultrasonic Sensor
Speed_of_Sound = 34300  # Speed of sound in cm/s

GPIO.setmode(GPIO.BOARD)
GPIO.setup(trig, GPIO.OUT)
GPIO.setup(echo, GPIO.IN)

def get_distance():
    # Send a 10us pulse to trigger the ultrasonic burst
    GPIO.output(trig, GPIO.HIGH)
    time.sleep(0.00001) # 10 microseconds
    GPIO.output(trig, GPIO.LOW)

    # Wait for the echo start
    while GPIO.input(echo) == 0:
        pulse_start = time.time()

    # Wait for the echo end
    while GPIO.input(echo) == 1:
        pulse_end = time.time()

    # Calculate pulse duration
    pulse_duration = pulse_end - pulse_start

    # Calculate distance (speed of sound is 34300 cm/s)
    distance = (pulse_duration * 34300) / 2

    return distance

# Async implementation
async def measure_distance():
    """Measure distance using the HC-SR04 ultrasonic sensor."""
    # Send a short 10µs pulse to trigger the measurement
    GPIO.output(TRIG, True)
    await asyncio.sleep(0.00001)
    GPIO.output(TRIG, False)

    # Wait for the echo start
    start_time = time.time()
    timeout = start_time + 0.02  # 20 ms timeout
    while GPIO.input(ECHO) == 0:
        start_time = time.time()
        if start_time > timeout:
            return None  # Timeout — no echo received

    # Wait for the echo end
    stop_time = time.time()
    timeout = stop_time + 0.02
    while GPIO.input(ECHO) == 1:
        stop_time = time.time()
        if stop_time > timeout:
            return None

    # Calculate distance (in cm)
    elapsed = stop_time - start_time
    distance = (elapsed * Speed_of_Sound) / 2
    return distance

async def distance_loop(interval):
    # Measure distance asynchronously every interval
    try:
        print("Starting asynchronous distance measurement (Ctrl+C to stop)...")
        await asyncio.sleep(2)
        while True:
            distance = await measure_distance()
            if distance is not None:
                print(f"Distance: {distance:.2f} cm")
            else:
                print("Measurement timeout (no echo)")
            await asyncio.sleep(interval)
    except asyncio.CancelledError:
        pass
    finally:
        GPIO.cleanup()
        print("GPIO cleaned up.")

async def main():
    # You could add other async tasks here in the future.
    task = asyncio.create_task(distance_loop(interval=0.5))
    try:
        await task
    except KeyboardInterrupt:
        print("\nStopping measurement...")
        task.cancel()
        await task

if __name__ == "__main__":
    asyncio.run(main())

# End of async implentation

try:
    while True:
        dist = get_distance()
        print(f"Distance: {dist:.2f} cm")
        time.sleep(1)

except KeyboardInterrupt:
    print("Measurement stopped by User")

finally:
    GPIO.cleanup()