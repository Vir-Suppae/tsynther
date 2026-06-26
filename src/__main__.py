# import tkinter as tk
# from tkinter import ttk
#
# root = tk.Tk()
# root.title("Tsynther")
# root.minsize(320, 240)
#
# frame = ttk.Frame(master=root)
# frame.pack(side="left", fill="y")
#
# button = ttk.Button(master=frame, text="hello")
# button.pack(side="right", fill="both", expand=True)
#
# button2 = ttk.Button(master=frame, text="hello")
# button2.pack(side="right", fill="both", expand=True)
#
# root.mainloop()
#

import numpy as np
import soundfile as sf

sampleRate = 44100

def sine(freq, dur, volume):
    t = np.linspace(0, dur, int(sampleRate * dur), endpoint=False)
    wave = np.sin(2 * np.pi * freq * t)
    return wave * volume

def square(freq, dur, volume):
    t = np.linspace(0, dur, int(sampleRate * dur), endpoint=False)
    wave = np.sign(np.sin(2 * np.pi * freq * t))
    return wave * volume

def triangle(freq, dur, volume):
    t = np.linspace(0, dur, int(sampleRate * dur), endpoint=False)
    wave = 2 * np.abs(2 * (t * freq % 1) - 1) - 1
    return wave * volume

def saw(freq, dur, volume):
    t = np.linspace(0, dur, int(sampleRate * dur), endpoint=False)
    wave = 2 * (t * freq % 1) - 1
    return wave * volume

combined = np.concatenate([
    triangle(440.0, 1.0, 0.9),
    sine(660, 1.0, 0.5)
])

sf.write("output.ogg", combined, sampleRate)
