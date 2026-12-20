# control the L298N device
from gpiozero import Motor

def motor_worker(motor_queue, stop_event):
    motor_a = Motor(forward=17, backward=27, enable=13)
    motor_b = Motor(forward=22, backward=23, enable=12)
    
    try:
        speed = 0.5

        while not stop_event.is_set():
            where = motor_queue.get()
            print(f'where: {where}')

            if where['cmd'] == 'forward':
                motor_a.forward(speed)
                motor_b.forward(speed)
            elif where['cmd'] == 'backward':
                motor_a.backward(speed)
                motor_b.backward(speed)
            elif where['cmd'] == 'left':
                motor_a.left(speed)
                motor_b.left(speed)
            elif where['cmd'] == 'right':
                motor_a.right(speed)
                motor_b.right(speed)
            elif where['cmd'] == 'stop':
                motor_a.stop()
                motor_b.stop()
            elif where['cmd'] == 'speed':
                speed = where['speed']
            else:
                print(f'cmd: {where}')
    except:
        pass



speeds = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]

while True:
    # Run both motors forward at 60% speed
    motor_a.forward(0.6)
    motor_b.forward(0.6)
    sleep(2)

    for s in speeds:
        print(f"speed: {s}")
        motor_a.forward(s)
        motor_b.forward(s)
        sleep(2)

    # Reverse at 40% speed
    motor_a.backward(0.4)
    motor_b.backward(0.4)
    sleep(2)