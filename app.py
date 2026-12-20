from device_detect import is_raspberry_pi
if not is_raspberry_pi():
    from camera_worker import camera_worker
else:
    from picamera2_worker import camera_worker

import time
import multiprocessing as mp
from flask import Flask, Response, render_template, request, jsonify

from servo_worker import servo_worker
from ranger_worker import ranger_worker
from motor_worker import motor_worker


app = Flask(__name__)

# HTML template for testing stream and servo controls

def generate_mjpeg(frame_queue):
    while True:
        frame_bytes = frame_queue.get()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html', title='Home')

@app.route('/video_feed')
def video_feed():
    return Response(generate_mjpeg(frame_queue),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/set_camera_angle', methods=['POST'])
def set_camera_angle():
    data = request.get_json()
    angle = data.get('angle', 0)
    
    # Flush older unexecuted commands so the servo moves to the most recent slider position
    while not servo_queue.empty():
        try:
            servo_queue.get_nowait()
        except mp.queues.Empty:
            break
            
    servo_queue.put({"device": "camera", "angle": angle})
    return jsonify({"status": "ok", "angle": angle})


@app.route('/set_ranger_angle', methods=['POST'])
def set_ranger_angle():
    data = request.get_json()
    angle = data.get('angle', 0)
    
    # Flush older unexecuted commands so the servo moves to the most recent slider position
    while not servo_queue.empty():
        try:
            servo_queue.get_nowait()
        except mp.queues.Empty:
            break
            
    servo_queue.put({"device": "ranger", "angle": angle})
    return jsonify({"status": "ok", "angle": angle})

@app.route('/distance', methods=['POST'])
def distance():
    data = request.get_json()
    print('/distance: ', data)

    print('send data to worker')
    ranger_queue.put(data)

    print('get data from worker')
    d = ranger_queue.get()
    print(f'got distance: {distance}')
    return jsonify({"status":"ok", "distance": d})

@app.route('/move_it', methods=['POST'])
def move_it():
    data = request.get_json()
    print('/move_it: ', data)
    motor_queue.put(data)
    return jsonify({"status":"ok"})



# ---------------------------------------------------------
# ENTRY POINT
# ---------------------------------------------------------
if __name__ == '__main__':
    # 'spawn' or 'fork' (Linux defaults to fork, which works well here)
    frame_queue = mp.Queue(maxsize=2)
    servo_queue = mp.Queue(maxsize=5)
    ranger_queue = mp.Queue(maxsize=1)
    motor_queue = mp.Queue(maxsize=2)

    stop_event = mp.Event()

    cam_proc = mp.Process(target=camera_worker, args=(frame_queue, stop_event), daemon=True)
    srv_proc = mp.Process(target=servo_worker, args=(servo_queue, stop_event), daemon=True)
    ranger_proc = mp.Process(target=ranger_worker, args=(ranger_queue, stop_event), daemon=True)
    motor_proc = mp.Process(target=motor_worker, args=(motor_queue, stop_event), daemon=True)

    cam_proc.start()
    srv_proc.start()
    ranger_proc.start()
    motor_proc.start()

    try:
        # IMPORTANT: use_reloader=False prevents Flask from spawning duplicate processes
        # and crashing with "Camera is already in use"
        app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False, threaded=True)
    except KeyboardInterrupt:
        print('KeyboardInterrupt')
    finally:
        stop_event.set()
        cam_proc.join(timeout=2)
        srv_proc.join(timeout=2)
        ranger_proc.join(timeout=2)
        motor_proc.join(timeout=2)