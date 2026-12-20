# control the L298N device
def motor_worker(motor_queue, stop_event):
    try:
        while not stop_event.is_set():
            where = motor_queue.get()
            print(f'where: {where}', flush=True)

    except:
        print('motor_worker exception')
