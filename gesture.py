import cv2
import mediapipe as mp
import threading
import time
import os

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class HandGestureController:
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.cap = None
        self.running = False
        self.thread = None
        
        # Game Control State
        self.state = {
            'steering': 0.0,
            'throttle': False,
            'brake': False,
            'nitro': False,
            'frame': None,
            'hand_detected': False
        }

        # MediaPipe Tasks Setup
        model_path = os.path.join(os.path.dirname(__file__), 'assets', 'hand_landmarker.task')
        
        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=1,
            min_hand_detection_confidence=0.5,
            min_hand_presence_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.landmarker = vision.HandLandmarker.create_from_options(options)

    def start(self):
        if self.running: return
        self.cap = cv2.VideoCapture(self.camera_index)
        self.running = True
        self.thread = threading.Thread(target=self._update_loop, daemon=True)
        self.thread.start()
        print("Gesture Controller Started (Tasks API).")

    def stop(self):
        self.running = False
        if self.thread: self.thread.join()
        if self.cap: self.cap.release()
        print("Gesture Controller Stopped.")

    def get_state(self):
        return self.state

    def _draw_landmarks(self, image, landmarks):
        h, w, c = image.shape
        # Connections for a hand (Indices)
        connections = [
            (0,1), (1,2), (2,3), (3,4), # Thumb
            (0,5), (5,6), (6,7), (7,8), # Index
            (5,9), (9,10), (10,11), (11,12), # Middle
            (9,13), (13,14), (14,15), (15,16), # Ring
            (13,17), (17,18), (18,19), (19,20), # Pinky
            (0,17) # Wrist to Pinky base
        ]
        
        # Draw points
        points = []
        for lm in landmarks:
            cx, cy = int(lm.x * w), int(lm.y * h)
            points.append((cx, cy))
            cv2.circle(image, (cx, cy), 5, (0, 255, 0), -1)
            
        # Draw lines
        for start_idx, end_idx in connections:
            if start_idx < len(points) and end_idx < len(points):
                cv2.line(image, points[start_idx], points[end_idx], (0, 255, 0), 2)

    def _update_loop(self):
        while self.running and self.cap.isOpened():
            success, image = self.cap.read()
            if not success: continue

            # Flip
            image = cv2.flip(image, 1)
            
            # Convert to MPImage
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)
            
            # Detect
            try:
                detection_result = self.landmarker.detect(mp_image)
            except RuntimeError:
                # Can happen if thread runs during shutdown
                break
            except Exception as e:
                print(f"Gesture Error: {e}")
                continue
            
            current_steering = 0.0
            throttle = False
            brake = False
            nitro = False
            hand_detected = False

            if detection_result.hand_landmarks:
                hand_detected = True
                # Get first hand
                hand_landmarks = detection_result.hand_landmarks[0]
                
                # Draw
                self._draw_landmarks(image, hand_landmarks)
                
                # Logic (Normalized coords)
                # 0: Wrist, 9: Middle MCP
                wrist = hand_landmarks[0]
                middle_mcp = hand_landmarks[9]
                
                dx = middle_mcp.x - wrist.x
                sensitivity = 2.0
                current_steering = max(-1.0, min(1.0, dx * sensitivity))

                # Count Fingers
                fingers = self._count_fingers(hand_landmarks)
                
                if fingers == 0 or fingers == 1:
                    brake = True
                elif fingers == 2:
                    nitro = True
                    throttle = True
                elif fingers >= 3:
                    throttle = True

                # Debug Text Removed for Professional UI (Handled by HUD)
                # cv2.putText(image, f"Steer: {current_steering:.2f}", (10, 30), 
                #             cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                status = "IDLE"
                if brake: status = "BRAKE"
                elif nitro: status = "NITRO"
                elif throttle: status = "GAS"
                # cv2.putText(image, status, (10, 110), 
                #             cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            self.state = {
                'steering': current_steering,
                'throttle': throttle,
                'brake': brake,
                'nitro': nitro,
                'frame': image,
                'hand_detected': hand_detected
            }
            # time.sleep(0.01)

    def _count_fingers(self, landmarks):
        count = 0
        tips = [8, 12, 16, 20]
        pip = [6, 10, 14, 18]
        
        # Y is down. Tip above PIP means y_tip < y_pip
        for i in range(4):
            if landmarks[tips[i]].y < landmarks[pip[i]].y:
                count += 1
        return count
