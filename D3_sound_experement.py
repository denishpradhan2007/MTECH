import numpy as np
from scipy.io.wavfile import write
from playsound import playsound

def play_note(frequency, duration=1.0):
    sample_rate = 44100
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    wave = np.sin(frequency * t * 2 * np.pi)
    audio = wave * (2**15 - 1) / np.max(np.abs(wave))
    audio = audio.astype(np.int16)
    write("note.wav", sample_rate, audio)
    playsound("note.wav")

# Play A3 note
A3 = 220.00
play_note(A3)
