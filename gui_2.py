import tkinter as tk

def greet():
    label.config(text="Hello, world!")

root = tk.Tk()
label = tk.Label(root, text="Click the button to say hello.")
label.pack()

button = tk.Button(root, text="Click me", command=greet)
button.pack()

root.mainloop()