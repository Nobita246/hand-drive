# HandDrive - Gesture Controlled Racing Game

HandDrive is an interactive 2D racing game where you control a car using hand gestures detected by your webcam.

## 🏁 Features
- **Gesture Control**: Steer by tilting your hand, accelerate by opening your hand, and brake by making a fist.
- **Dynamic Track**: Infinite scrolling track with lane markings and grass.
- **AI Opponents**: Dodge bot cars that move at varying speeds.
- **Nitro Boost**: Use the "Peace" (V) sign for a speed boost.
- **Retro UI**: Neon-styled HUD showing speed, distance, and gesture status.

## 🛠️ Installation

1. **Install Python 3.8+**
2. **Install Dependencies**:
   ```bash
   pip install pygame opencv-python mediapipe numpy
   ```

## 🎮 How to Play

1. Run the game:
   ```bash
   python main.py
   ```
2. **Menu**: Show an **Open Hand** (5 fingers) to start the game.
3. **Controls**:
   - **Steer**: Tilt your hand Left/Right.
   - **Accelerate**: Open Hand (All fingers extended).
   - **Brake**: Closed Fist.
   - **Nitro**: Peace Sign (Index + Middle finger up).
   - **Pause/Quit**: Press 'Q' on keyboard to quit or return to menu.

## 📂 Project Structure
- `main.py`: Game loop and entry point.
- `gesture.py`: Computer vision logic handling webcam input.
- `car.py`: Player and Bot car logic.
- `track.py`: Road rendering and collision system.
- `ui.py`: HUD and Menus.
- `assets/`: Images and resources.

## ⚠️ Troubleshooting
- Ensure your webcam is connected.
- If the game lags, ensure you have good lighting for the camera.
- If `cv2` fails, try installing `opencv-python-headless` if you don't need windowed CV debugging (though the game uses Pygame for display).

Enjoy the race! 🏎️💨
