import time
#from adafruit_servokit import ServoKit
import multiprocessing as mp


def servo_worker(servo_queue, stop_event):
#    kit = ServoKit(channels=16)
    angles = [0, 45, 90, 135, 90, 45]
    servos = [0, 1]

    try:
        iangle = 0
        while not stop_event.is_set():
            try:
                #for s in servos:
#                    kit.servo[s].angle = angles[iangle]
                #    print(f'servo: {s} to angle: {iangle}: {angles[iangle]}')
                #iangle = iangle + 1
                #if iangle > len(servos):
                #    iangle = 0

                # fix to read the servo queue for what to do


                # Wait briefly for a new angle command
                angle = servo_queue.get(timeout=0.1)
                print(f'angle: {angle}')

    #            servo.angle = max(-90, min(90, angle))  # Clamp between -90 and 90
            #except mp.queues.Empty:
            except:
                continue
    finally:
        pass
