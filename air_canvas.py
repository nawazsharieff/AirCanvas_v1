import cv2
import numpy as np
import mediapipe as mp
from collections import deque

# 1. Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# 2. Setup drawing variables
points = deque(maxlen=512)
canvas = None
clear_button_rect = [20, 20, 140, 70]

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
        
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    
    if canvas is None:
        canvas = np.zeros_like(frame)

    # Draw the CLEAR button
    cv2.rectangle(frame, (clear_button_rect[0], clear_button_rect[1]), 
                  (clear_button_rect[2], clear_button_rect[3]), (0, 0, 255), cv2.FILLED)
    cv2.putText(frame, "CLEAR", (35, 53), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)
    
    # Reset center to None at the start of every frame
    center = None

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Store all 21 landmarks for easier access
            lm = hand_landmarks.landmark
            
            # Get raw pixel coordinates for Index Tip (8) and Middle Tip (12)
            ix, iy = int(lm[8].x * w), int(lm[8].y * h)
            
            # 3. GESTURE RECOGNITION LOGIC
            # We check if a finger is "up" by seeing if its tip is physically higher 
            # (lower y-value) than its corresponding bottom knuckle (MCP joint).
            index_is_up = lm[8].y < lm[5].y
            middle_is_up = lm[12].y < lm[9].y
            
            # Scenario A: Peace Sign -> Hover Mode (Don't Draw)
            if index_is_up and middle_is_up:
                center = None
                # Draw a BLUE cursor with text to show you are hovering
                cv2.circle(frame, (ix, iy), 12, (255, 0, 0), cv2.FILLED)
                cv2.putText(frame, "HOVER MODE", (ix + 20, iy), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
                
            # Scenario B: Only Index Finger -> Draw Mode
            elif index_is_up and not middle_is_up:
                center = (ix, iy)
                # Draw a GREEN cursor to show you are actively drawing
                cv2.circle(frame, center, 12, (0, 255, 0), cv2.FILLED)
            
            # 4. Check for CLEAR button collision (using the index finger coordinate)
            if (clear_button_rect[0] < ix < clear_button_rect[2]) and \
               (clear_button_rect[1] < iy < clear_button_rect[3]):
                canvas = np.zeros_like(frame)
                points.clear()
                center = None # Prevent drawing a line into the button
                cv2.rectangle(frame, (clear_button_rect[0], clear_button_rect[1]), 
                              (clear_button_rect[2], clear_button_rect[3]), (255, 255, 255), 3)

    # 5. Path Memory Updates
    if center is not None:
        points.append(center)
    else:
        # Appending 'None' physically breaks the continuous line in the drawing loop below
        points.append(None)

    # 6. Render the drawing paths
    for i in range(1, len(points)):
        if points[i - 1] is None or points[i] is None:
            continue
        
        cv2.line(canvas, points[i - 1], points[i], (255, 0, 255), 5)
        cv2.line(frame, points[i - 1], points[i], (255, 0, 255), 5)

    combined_display = cv2.addWeighted(frame, 1, canvas, 0.5, 0)
    cv2.imshow("AI Air Canvas (Gestures)", combined_display)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()