import time
from adafruit_servokit import ServoKit
import multiprocessing as mp


def servo_worker(servo_queue, stop_event):
    kit = ServoKit(channels=16)

    try:
        while not stop_event.is_set():
            try:
                # Wait briefly for a new angle command
                cmd = servo_queue.get(timeout=0.1)
                print('command: ', cmd)
                print(f'angle: {cmd['device']}: {cmd['angle']}')

                angle = max(-90, min(90, cmd['angle']))  # Clamp between -90 and 90
                kit.servo[0].angle = angle

            except mp.queues.Empty:
                continue
    finally:
        pass
