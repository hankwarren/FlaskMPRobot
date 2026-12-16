import time
#from adafruit_servokit import ServoKit
import multiprocessing as mp


def servo_worker(servo_queue, stop_event):
    kit = ServoKit(channels=16)

    try:
        iangle = 0
        while not stop_event.is_set():
            try:
                # Wait briefly for a new angle command
                cmd = servo_queue.get(timeout=0.1)
                print(cmd)
                print(f'angle: {cmd.device}: {cmd.angle}')

    #            servo.angle = max(-90, min(90, angle))  # Clamp between -90 and 90
            #except mp.queues.Empty:
            except:
                continue
    finally:
        pass
