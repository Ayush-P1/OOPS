import tkinter as tk

# Function to change the label text
def change_text():
    label.config(text="Button Clicked!")

# Create the main window
root = tk.Tk()
root.title("Tkinter Example")
root.geometry("300x200")  # Set the window size

# Create a label
label = tk.Label(root, text="Hello, Tkinter!", font=("Helvetica", 16))
label.pack(pady=20)  # Add some vertical padding

# Create a button
button = tk.Button(root, text="Click Me!", command=change_text)
button.pack(pady=10)

# Start the GUI event loop
root.mainloop()
