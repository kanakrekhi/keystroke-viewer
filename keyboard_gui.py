import tkinter as tk
from pynput import keyboard

# variable to control start/stop
running = False

# function runs when key is pressed
def on_press(key):
    if running:
        try:
            # normal keys (a, b, c)
            text_box.insert(tk.END, key.char)
        except:
            # special keys (space, enter)
            text_box.insert(tk.END, " ")

# start button
def start():
    global running
    running = True

# stop button
def stop():
    global running
    running = False

# GUI window
root = tk.Tk()
root.title("Keystroke Viewer")

# text box to show keys
text_box = tk.Text(root, height=10, width=40)
text_box.pack()

# buttons
tk.Button(root, text="Start", command=start).pack()
tk.Button(root, text="Stop", command=stop).pack()

# keyboard listener
listener = keyboard.Listener(on_press=on_press)
listener.start()

# run app
root.mainloop()