# control the L298N device
from gpiozero import Motor
import debugpy


def motor_worker(motor_queue, stop_event):

    # Allow other computers to attach to debugpy at this IP address and port.
    debugpy.listen(("0.0.0.0", 5678))
    print("Waiting for debugger attach...")
    debugpy.wait_for_client()  # Pauses execution until you connect



    motor_a = Motor(forward=17, backward=27, enable=13)
    motor_b = Motor(forward=22, backward=23, enable=12)
    
    try:
        speed = 0.5
        motor_a.forward(speed)
        motor_b.forward(speed)

        while not stop_event.is_set():
            where = motor_queue.get()
            print(f'where: {where}', flush=True)

            if where['cmd'] == 'direction':
                if where['direction'] == 'forward':
                    motor_a.forward(speed)
                    motor_b.forward(speed)
                elif where['direction'] == 'backward':
                    motor_a.backward(speed)
                    motor_b.backward(speed)
                elif where['direction'] == 'left':
                    motor_a.left(speed)
                    motor_b.left(speed)
                elif where['direction'] == 'right':
                    motor_a.right(speed)
                    motor_b.right(speed)
                else: # stop
                    motor_a.stop()
                    motor_b.stop()

            elif where['cmd'] == 'speed':
                speed = where['speed']

            else:
                print(f'cmd: {where}', flush=True)
    except:
        pass
