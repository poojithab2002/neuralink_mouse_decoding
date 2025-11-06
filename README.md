# 🖱️ Mouse Movement Decoding

This project focuses on decoding handwritten input by analyzing recorded mouse movement data.  
It captures and processes velocity information from mouse activity, reconstructs the motion path,  
and attempts to determine what the user wrote based purely on their mouse movement.

---

## 🧩 Problem Statement

The objective is to reconstruct a sequence of handwritten characters from recorded mouse velocity data.  
The system receives timestamped X and Y velocity values and must infer what letters or words were drawn  
based on movement patterns and trajectory reconstruction.

---

## 📥 Input and 📤 Expected Output

**Input:**  
- A CSV file named `mouse_velocities.csv` containing the following columns:  
  - Timestamp  
  - X-axis velocity  
  - Y-axis velocity  

**Expected Output:**  
- A readable text string (in **ALL UPPERCASE**) that represents the content drawn by the user’s mouse movement.

---

## ⚙️ Working Logic

1. **Data Capture (`mouse_recorder.py`)**  
   - Continuously listens to the user’s mouse events.  
   - Records the X and Y velocities every few milliseconds.  
   - Saves this data to `mouse_velocities.csv`.

2. **Reconstruction and Analysis (`plot_mouse_recorder.py`)**  
   - Reads the recorded velocity data.  
   - Integrates the velocities to reconstruct position coordinates.  
   - Visualizes the trajectory to show what was drawn.  
   - Uses pauses and directional changes to segment strokes, helping to identify letters.

3. **Verification (`check_answer.py`)**  
   - Once a decoded string is obtained, this script verifies whether the solution matches the expected answer format.

---

## ▶️ How to Run / Test

# Record mouse movement data
python src/mouse_recorder.py

# Visualize recorded motion
python src/plot_mouse_recorder.py

# Verify decoded output
python src/check_answer.py

