# Week 1 - Exploring Python audio libraries and signal analysis
# Alhaan (26115019)
# Run from the project folder:  python src/week1_alhaan.py

import numpy as np                       
import soundfile as sf                  
import matplotlib.pyplot as plt         
from scipy.fft import rfft, rfftfreq     

# ---------- 1. Load and inspect the audio ----------
# x  = the sound, a long array of numbers between -1 and 1
# fs = sample rate, how many of those numbers make one second
x, fs = sf.read("audio/noisy_audio.wav")


if x.ndim == 2:
    x = x.mean(axis=1)

n = len(x)                               
duration = n / fs                        
print("Sample rate:", fs, "Hz")
print("Number of samples:", n)
print("Duration:", duration, "seconds")

# ---------- 2. Time domain: WHEN is it loud? ----------
# 0, 1, 2, ... divided by fs gives the time of every sample in seconds
t = np.arange(n) / fs

plt.figure(figsize=(12, 4))
plt.plot(t, x, linewidth=0.5)
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Time domain: noisy_audio.wav")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("screenshots/week1_alhaan_time.png", dpi=150)

# ---------- 3. Frequency domain: WHICH pitches are inside? ----------
# rfft gives one complex number per frequency. np.abs keeps only its strength.
# Multiplying by 2/n turns that strength back into the size of the wave.
magnitude = np.abs(rfft(x)) * 2 / n
# rfftfreq tells which frequency (Hz) each value belongs to.
# d is the time between two samples. The highest frequency is fs/2 (Nyquist).
freqs = rfftfreq(n, d=1 / fs)

fig, (top, bottom) = plt.subplots(2, 1, figsize=(12, 8))
top.plot(freqs, magnitude, linewidth=0.5)
top.set_title("Frequency domain: full range (the 45 Hz spike hides everything)")
bottom.plot(freqs, magnitude, linewidth=0.5)
bottom.set_xlim(0, 10000)
bottom.set_ylim(0, 0.012)
bottom.set_title("Zoomed in: voice below about 4000 Hz, thin spike at 3000 Hz")
for ax in (top, bottom):
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Magnitude")
    ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("screenshots/week1_alhaan_frequency.png", dpi=150)

# ---------- 4. Check: what is left when nobody speaks? ----------
# Between 4.8 s and 5.4 s the speaker pauses, so that part is only noise.
# Whatever frequencies appear there must be the background noise.
pause = x[int(4.8 * fs):int(5.4 * fs)]
pause_magnitude = np.abs(rfft(pause)) * 2 / len(pause)
pause_freqs = rfftfreq(len(pause), d=1 / fs)

plt.figure(figsize=(12, 4))
plt.semilogy(pause_freqs, pause_magnitude, linewidth=0.7)
plt.ylim(1e-6, 1)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude (log scale)")
plt.title("Only the pause (4.8 s to 5.4 s): this is the noise")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("screenshots/week1_alhaan_noise_only.png", dpi=150)

plt.show()                               
# ---------- 5. Observation ----------
# Voice: about 90 Hz to 4000 Hz, strongest below about 1000 Hz. Sharp sounds
#        like "s" reach higher. These humps disappear in the pause.
# Noise: 1) a strong low hum at 45 Hz
#        2) a thin whistle at 3000 Hz, which is INSIDE the voice range
#        3) hiss that starts around 6000 Hz and is strongest above 9000 Hz
#        All three are still there in the pause, so they are not the voice.
# When I listened: at 45hz I heard a very low hum sound which wasnt much audible,
# at 3khz I heard an annoying whistle sound and at 9khz I heard irritating hiss like sound.
