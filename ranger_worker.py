# for the Grove Ultrasonic Ranger (https://wiki.seeedstudio.com/Grove-Ultrasonic_Ranger/)

import time
import gpiozero as GPIO
import multiprocessing as mp


SIG_PIN = 17  # BCM GPIO 17 (physical Pin 11)
TIMEOUT = 0.02

def ranger_worker(ranger_queue, stop_event):

  #GPIO.setmode(GPIO.BCM)
  #GPIO.setwarnings(False)

  print('starting the rander_worker')
  distance = get_distance_cm()
  print(f'distance: {distance} cm')

  try:
    while not stop_event.is_set():
      req = ranger_queue.get()
      print('from queue: ', req)
      distance = get_distance_cm()
      print('distance: ', distance)
      ranger_queue.put(distance)
      print('data put')
  except:
      pass
    
def get_distance_cm():
  GPIO.setup(SIG_PIN, GPIO.OUT)
  GPIO.output(SIG_PIN, False)
  time.sleep(0.002)

  # Send a short pulse to trigger the ultrasonic burst
  GPIO.output(SIG_PIN, True)
  time.sleep(0.00001)
  GPIO.output(SIG_PIN, False)

  # Switch to input and time the echo pulse
  GPIO.setup(SIG_PIN, GPIO.IN)
  start_time = time.time()
  watch_start = start_time

  while GPIO.input(SIG_PIN) == 0:
    start_time = time.time()
    if start_time - watch_start > TIMEOUT:
      return None

  end_time = start_time
  watch_echo = start_time
  while GPIO.input(SIG_PIN) == 1:
    end_time = time.time()
    if end_time - watch_echo > TIMEOUT:
      return None

  duration = end_time - start_time
  # Sound travels ~34,300 cm/s; divide by 2 for round-trip distance
  return (duration * 34300) / 2



#try:
#  while True:
#    dist = get_distance_cm()
#    if dist is not None:
#      print(f"Distance: {dist:.1f} cm")
#    else:
#      print("Out of range / timeout")
#    time.sleep(0.5)
#except KeyboardInterrupt:
#  GPIO.cleanup()