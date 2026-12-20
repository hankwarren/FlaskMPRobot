from gpiozero import Motor
from time import sleep

motor_a = Motor(forward=17, backward=27, enable=13)
motor_b = Motor(forward=22, backward=23, enable=12)
speeds = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]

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

    for s in speeds:
        print(f"speed: {s}")
        motor_a.backward(s)
        motor_b.backward(s)
        sleep(2)

