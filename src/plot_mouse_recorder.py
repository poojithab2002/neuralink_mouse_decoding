# config
CSV_PATH = "mouse_velocities.csv"
DT = 0.015                  # seconds per sample
STROKE_PAUSE_PERCENT = 15   # low-speed threshold (%)
STROKE_DEBOUNCE_WINDOW = 8  # samples
LETTER_PAUSE_SAMPLES = 40   # gap between strokes to start a new letter

# load
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv(CSV_PATH)
assert {"velocity_x","velocity_y"}.issubset(df.columns), "needs velocity_x, velocity_y"

dx = df["velocity_x"].to_numpy(float)
dy = df["velocity_y"].to_numpy(float)

# integrate
x = np.cumsum(dx)
y = np.cumsum(-dy)   # flip y up
x -= x.min(); y -= y.min()
N = len(x)

# path plot
plt.figure(figsize=(10,4))
plt.plot(x, y, 1)
plt.axis("equal"); plt.axis("off")
plt.title("path")
plt.show()

# strokes from pauses
speed = np.hypot(dx, dy) / max(DT, 1e-6)
thr = np.percentile(speed, STROKE_PAUSE_PERCENT)
is_pause = speed < thr

pause_runs = np.convolve(is_pause.astype(int),
                         np.ones(STROKE_DEBOUNCE_WINDOW, int),
                         mode="same") >= int(0.75*STROKE_DEBOUNCE_WINDOW)

strokes = []
stroke_ranges = []
sx, sy = 0.0, 0.0
curr = [(sx, sy)]
start_idx = 0
for i in range(N):
    sx += dx[i]; sy += -dy[i]
    curr.append((sx, sy))
    if pause_runs[i]:
        if len(curr) > 2:
            strokes.append(np.array(curr))
            stroke_ranges.append((start_idx, i))
        curr = [(sx, sy)]
        start_idx = i + 1
if len(curr) > 1:
    strokes.append(np.array(curr))
    stroke_ranges.append((start_idx, N - 1))

print(f"strokes: {len(strokes)}")

# quick strokes view
plt.figure(figsize=(10,4))
for s in strokes:
    xs, ys = s[:,0], s[:,1]
    plt.plot(xs - xs.min(), ys - ys.min(), 1)
plt.axis("equal"); plt.axis("off")
plt.title("strokes")
plt.show()

# letters from gaps
letters = []
curr_letter = []
prev_end = None

for s, (start_i, end_i) in zip(strokes, stroke_ranges):
    if prev_end is None:
        curr_letter = [s]
    else:
        gap = start_i - prev_end
        if gap >= LETTER_PAUSE_SAMPLES:
            letters.append(curr_letter)
            curr_letter = [s]
        else:
            curr_letter.append(s)
    prev_end = end_i

if curr_letter:
    letters.append(curr_letter)

print(f"letters: {len(letters)} (gap ≥ {LETTER_PAUSE_SAMPLES})")

# show letters
for i, L in enumerate(letters, 1):
    plt.figure(figsize=(2.5, 2.5))
    pts = np.vstack(L)
    bx, by = pts[:,0].min(), pts[:,1].min()
    for s in L:
        xs = s[:,0] - bx
        ys = s[:,1] - by
        plt.plot(xs, ys, 2)
    plt.axis("equal"); plt.axis("off")
    plt.title(f"{i}")
    plt.show()
