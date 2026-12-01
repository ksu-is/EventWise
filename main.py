
import tkinter as tk
from tkinter import ttk


# Create the main EventWise application window
root = tk.Tk()
root.title("EventWise - Event Management")
root.geometry("800x550")
root.resizable(True, True)

# Set the application background
root.configure(bg="#F5F3FA")

# Create the main heading
title_label = tk.Label(
    root,
    text="Welcome to EventWise!",
    font=("Arial", 26, "bold"),
    bg="#F5F3FA",
    fg="#594477"
)
title_label.pack(pady=(50, 10))

# Add a short description
description_label = tk.Label(
    root,
    text="Your personal event planning and management tool.",
    font=("Arial", 12),
    bg="#F5F3FA",
    fg="#555555"
)
description_label.pack(pady=10)

# Create a welcome message
welcome_label = tk.Label(
    root,
    text="Plan events, organize tasks, and keep track of your budget.",
    font=("Arial", 11),
    bg="#F5F3FA",
    fg="#555555"
)
welcome_label.pack(pady=20)

# Add a button to get started
def get_started():
    message_label.config(text="Your event planning journey starts here!")

start_button = ttk.Button(
    root,
    text="Get Started",
    command=get_started
)
start_button.pack(pady=15)

# Display messages when the button is clicked
message_label = tk.Label(
    root,
    text="",
    font=("Arial", 11, "bold"),
    bg="#F5F3FA",
    fg="#594477"
)
message_label.pack(pady=10)

# Run the application
root.mainloop()
