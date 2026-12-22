# for the Grove Ultrasonic Ranger (https://wiki.seeedstudio.com/Grove-Ultrasonic_Ranger/)

import time
from gpiozero import DigitalOutputDevice, DigitalInputDevice 
from flask import jsonify


SIG_PIN = 5     # GPIO 5
TIMEOUT = 0.02

def ranger_worker(ranger_queue, stop_event):
  print('starting ranger_worker')

  while True:
    try:
        thing = ranger_queue.get()
        print(f'trigger the ranger: {thing}')

        distance = get_distance_cm()

        print('return distance')
        ranger_queue.put( jsonify({'distance': distance}))
    except:
        print('ranger_worker exception')


def get_distance_cm():
    print('get_distance_cm')

    # 1. Send a 10-microsecond trigger pulse
    trig = DigitalOutputDevice(SIG_PIN)
    trig.off()
    time.sleep(0.000002)  # 2 µs settle
    trig.on()
    time.sleep(0.000010)  # 10 µs trigger pulse
    trig.off()
    trig.close()          # Release pin so it can become an input

    # 2. Listen for the echo pulse on the same pin
    echo = DigitalInputDevice(SIG_PIN)
    
    # Wait for echo pin to go HIGH (with timeout)
    timeout = time.monotonic() + 0.05
    while not echo.value:
        if time.monotonic() > timeout:
            echo.close()
            print('first echo: timeout')
            return None

    pulse_start = time.monotonic()

    # Wait for echo pin to go LOW (with timeout)
    timeout = time.monotonic() + 0.05
    while echo.value:
        if time.monotonic() > timeout:
            echo.close()
            print(f'second echo timeout pulse_start: {pulse_start} timeout: {timeout}')
            return None

    pulse_end = time.monotonic()
    echo.close()

    print(f'pulse width: {pulse_end - pulse_start}')

    # 3. Calculate distance (speed of sound = 34300 cm/s, divided by 2 for round trip)
    pulse_duration = pulse_end - pulse_start
    distance_cm = (pulse_duration * 34300) / 2
    return round(distance_cm, 1)
