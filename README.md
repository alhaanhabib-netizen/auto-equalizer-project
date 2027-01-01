# Real-Time Audio Equalizer & Noise Canceler

A Python project that removes background noise from a voice and lets you adjust
bass, mids and treble. It starts with an audio file and ends with live audio.

## Setup

```
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Folders

| Folder | Contents |
|---|---|
| `src/` | Python scripts |
| `audio/` | The noisy recording |
| `screenshots/` | Plots made by the scripts |

## Week 1: Signal analysis

Run from the project folder:

```
python src/week1_alhaan.py
```

The recording is 10 seconds long, mono, with a sample rate of 44,100 Hz.

| Part of the sound | Where it is |
|---|---|
| Voice | about 90 Hz to 4000 Hz |
| Low hum | 45 Hz |
| Whistle | 3000 Hz |
| Hiss | from about 6000 Hz, strongest above 9000 Hz |

![Time plot](screenshots/week1_alhaan_time.png)
![Frequency plot](screenshots/week1_alhaan_frequency.png)
![Noise only](screenshots/week1_alhaan_noise_only.png)

`src/week1_alhaan_experiments.py` makes test tones and adds extra noise to the
recording, to hear how different frequencies sound.
