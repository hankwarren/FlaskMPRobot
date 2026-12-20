import cv2

def camera_worker(frame_queue, stop_event):
    print('starting camera_worker (opencv)')
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open camera")
        stop_event.set()
        return
    else:
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    try:
        while not stop_event.is_set():
            ret, frame_bgr = cap.read()
            if not ret:
                break

            # Convert RGB to BGR for OpenCV
            #frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

            # --- Example OpenCV Processing ---
            #  Draw a crosshair in the center
            h, w, _ = frame_bgr.shape
            
            cv2.circle(frame_bgr, (w // 2, h // 2), 20, (0, 255, 0), 2)
            # ---------------------------------

            # Encode frame to JPEG to minimize Queue serialization overhead
            ret, buffer = cv2.imencode('.jpg', frame_bgr, [cv2.IMWRITE_JPEG_QUALITY, 80])
            if not ret:
                continue

            # Keep only the latest frame in the queue to prevent latency buildup
            if frame_queue.full():
                try:
                    frame_queue.get_nowait()
                except mp.queues.Empty:
                    pass
                    
            frame_queue.put(buffer.tobytes())
    except:
        print('camera_worker exception')
    finally:
        cap.release()
