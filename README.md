# AI Air Canvas (Gesture-Based Drawing)

An interactive Computer Vision application built with **OpenCV** and **MediaPipe** that enables users to draw on a digital canvas in real-time using hand gestures via a webcam.

---

## 🚀 Features

- **Real-Time Hand Tracking:** Detects 21 3D hand landmarks using MediaPipe.
- **Gesture Recognition:**
  - **Draw Mode** *(Index finger up)*: Actively draws lines on screen with a green visual indicator.
  - **Hover Mode** *(Index + Middle fingers up / Peace sign)*: Moves the pointer without drawing (blue visual indicator).
  - **Clear Canvas**: Tap the **CLEAR** button in the top-left corner with your index finger to reset the canvas.
- **Overlay Rendering:** Smooth continuous line drawing blended onto the live video feed.

---

## 📦 Requirements & Dependencies

Install the required Python packages before running the script:

```bash
pip install opencv-python mediapipe numpy
```

---

## 🛠️ Usage

1. Save the code into a file named `main.py`.
2. Run the application:
   ```bash
   python main.py
   ```
3. Control the canvas:
   - Extend **Index Finger** to draw.
   - Extend **Index & Middle Fingers** to pause/hover.
   - Hover over the red **CLEAR** box (top-left) to erase everything.
   - Press **`q`** on your keyboard to exit.
