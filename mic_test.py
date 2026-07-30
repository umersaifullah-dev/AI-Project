import sounddevice as sd

print("Listening...")

recording = sd.rec(5 * 44100, samplerate=44100, channels=1) 

sd.wait()

print("I heard something!")