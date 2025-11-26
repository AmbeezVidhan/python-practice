import tkinter as tk

def launch_gui():
    window = tk.Tk()
    window.title("Nepal Stock AI")

    label = tk.Label(window, text="Welcome to Nepal Stock AI Agent")
    label.pack()

    # Add more UI elements here

    window.mainloop()
