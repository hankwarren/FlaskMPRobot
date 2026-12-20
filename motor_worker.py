# control the L298N device
from gpiozero import Motor


def motor_worker(motor_queue, stop_event):
    print('starting motor_worker')

    motor_a = Motor(forward=17, backward=27, enable=13)
    motor_b = Motor(forward=22, backward=23, enable=12)
    
    try:
        speed = 0.5
        last_direction = "forward"

        while not stop_event.is_set():
            where = motor_queue.get()
            #print(f'where: {where}', flush=True)

            if where['cmd'] == 'direction':
                if where['direction'] == 'forward':
                    last_direction = where['direction']
                    motor_a.forward(speed)
                    motor_b.forward(speed)
                elif where['direction'] == 'backward':
                    last_direction = where['direction']
                    motor_a.backward(speed)
                    motor_b.backward(speed)
                elif where['direction'] == 'left':
                    last_direction = where['direction']
                    motor_a.forward(speed)
                    motor_b.backward(speed)
                elif where['direction'] == 'right':
                    last_direction = where['direction']
                    motor_a.backward(speed)
                    motor_b.forward(speed)
                else: # stop
                    motor_a.stop()
                    motor_b.stop()

            elif where['cmd'] == 'speed':
                speed = where['speed']
                if last_direction == 'forward':
                    motor_a.forward(speed)
                    motor_b.forward(speed)
                elif last_direction == 'backward':
                    motor_a.backward(speed)
                    motor_b.backward(speed)
                elif last_direction == 'left':
                    motor_a.forward(speed)
                    motor_b.backward(speed)
                elif last_direction == 'right':
                    last_direction = where['direction']
                    motor_a.backward(speed)
                    motor_b.forward(speed)

            else:
                print(f'cmd: {where}', flush=True)
    except:
        pass
