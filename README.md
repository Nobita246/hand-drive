# HandDrive - Gesture Controlled Racing Game 🏎️💨

**HandDrive** is a futuristic 2D racing game where you control a high-speed car using real-time hand gestures captured by your webcam. Built with **Python**, **Pygame**, and **MediaPipe**, it features a professional simulation-style UI, realistic physics, and smart AI opponents.

---

## ✨ Features

-   **🖐️ Gesture Control**:
    -   **Steer**: Tilt your hand Left/Right.
    -   **Accelerate**: Open your hand (5 fingers).
    -   **Brake**: Make a Fist (0-1 fingers).
    -   **Nitro Boost**: Show a "Peace" sign (2 fingers).
-   **🏎️ Realistic Gameplay**:
    -   **Physics**: Smooth acceleration, friction, and steering mechanics.
    -   **AI Bots**: Smart opponents that change lanes and dodge traffic.
    -   **Collision**: Pixel-perfect collision detection logic.
-   **🎨 Professional UI**:
    -   **Glassmorphism HUD**: Modern, semi-transparent dashboard.
    -   **Real-time Telemetry**: Speedometer, distance tracker, and gesture status.
    -   **Live Cam Overlay**: See your hand tracking in real-time.
-   **🛣️ Dynamic Environment**:
    -   **Infinite Track**: Seamlessly scrolling asphalt texture.
    -   **Rumble Strips**: Realistic road edges.

---

## 🛠️ Installation Guide

Follow these steps to set up the project on your machine.

### 1. Prerequisites
-   **Python 3.8** or higher (Tested on Python 3.13).
-   A working **Webcam**.

### 2. Set Up Virtual Environment (Recommended)
It's best to run this project in a virtual environment to keep dependencies clean.

```bash
# Create a virtual environment named 'venv'
python -m venv venv

# Activate the virtual environment
# On Linux/macOS:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate
```

### 3. Install Dependencies
Install the required libraries using `pip`.

```bash
pip install pygame opencv-python mediapipe numpy
```

> **Note:** If you are on a headless server or have issues with `opencv-python`, you might need `opencv-python-headless`, but a windowing system is required for the game display.

---

## 🎮 How to Play

1.  **Run the Game**:
    ```bash
    python main.py
    ```

2.  **Navigate Menu**:
    -   Show an **Open Hand** to start the race.
    -   Press **'Q'** or make a **Fist** to exit at any time.

3.  **Driving**:
    -   **Steer**: Tilt your wrist. Imagine your hand is gripping a virtual steering wheel at the top.
    -   **Gas**: Keep your hand open to maintain speed.
    -   **Brake**: Close your hand if you see a bot ahead!
    -   **Nitro**: Flash the Peace sign for a burst of speed.

---

## 📂 Project Structure

-   `main.py`: The heart of the game. Manages the game loop, states, and updates.
-   `gesture.py`: Computer Vision module using MediaPipe Tasks API for hand tracking.
-   `car.py`: Defines `PlayerCar` and `BotCar` classes with physics properties.
-   `track.py`: Handles infinite scrolling, rendering, and collision logic.
-   `ui.py`: Renders the Heads-Up Display (HUD) and menus.
-   `assets/`: Contains game images and sound effects.

---

## ⚠️ Troubleshooting

-   **Webcam Not Working?** Ensure no other app is using the camera. Check `camera_index` in `gesture.py`.
-   **Laggy?** Ensure you are running in a well-lit environment for better hand detection.
-   **Crash on Audio?** The game will run in silent mode if sound assets are missing.
-   **Collision Issues?** The hitboxes are tuned for the car size. Try to avoid side-swiping bots!

---

**Enjoy the Drive!** 🏁
