# Week 1 experiments - what do different frequencies and noises sound like?
# Keep the volume LOW and use headphones.
# Run from the project folder:  python src/week1_alhaan_experiments.py

import os
import numpy as np
import soundfile as sf

OUT = "audio/experiments"
os.makedirs(OUT, exist_ok=True)          # create the folder if it is missing

x, fs = sf.read("audio/noisy_audio.wav")
if x.ndim == 2:
    x = x.mean(axis=1)
t = np.arange(len(x)) / fs               # time of every sample

# Pure tones: 45 Hz and 3000 Hz are the two tones found in the noisy file
for f in [45, 200, 1000, 3000, 8000]:
    tone = 0.1 * np.sin(2 * np.pi * f * t)
    sf.write(f"{OUT}/tone_{f}Hz.wav", tone, fs)

# Add extra hiss (random numbers) to the recording
rng = np.random.default_rng(0)
hiss = 0.05 * rng.standard_normal(len(x))
# np.clip keeps every value between -1 and 1, the limit of a .wav file
sf.write(f"{OUT}/voice_more_hiss.wav", np.clip(x + hiss, -1, 1), fs)

# Add an extra 1000 Hz beep to the recording
beep = 0.1 * np.sin(2 * np.pi * 1000 * t)
sf.write(f"{OUT}/voice_plus_beep.wav", np.clip(x + beep, -1, 1), fs)

print("Saved 7 files in", OUT)
