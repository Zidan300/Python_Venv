import os
from pynput import keyboard

word = "Bitch Detected"
stop = False

def on_press(key):
    global stop
    try:
        if key.char == 'q':  # Press 'q' to stop
            stop = True
            return False
    except AttributeError:
        pass

listener = keyboard.Listener(on_press=on_press)
listener.start()

print("Press 'q' to stop speaking.")

while not stop:
    os.system(f'say "{word}"')
