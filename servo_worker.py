import time
from adafruit_servokit import ServoKit
import multiprocessing as mp


def servo_worker(servo_queue, stop_event):
    kit = ServoKit(channels=16)
    devices = {"ranger": 0, "camera": 1}

    try:
        while not stop_event.is_set():
            try:
                # Wait briefly for a new angle command
                cmd = servo_queue.get(timeout=0.1)
                print('command: ', cmd)

                idevice = devices[cmd['device']]
                angle = cmd['angle']
                print(f'servo: {idevice}  andlg: {angle}')

                #angle = max(-90, min(90, cmd['angle']))  # Clamp between -90 and 90
                kit.servo[idevice].angle = angle

            except mp.queues.Empty:
                continue
    finally:
        pass
