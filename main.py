
import tkinter as tk
from tkinter import ttk

# =====================================
# EVENTWISE - EVENT MANAGEMENT APP
# =====================================

# Main application window
root = tk.Tk()
root.title("EventWise - Event Management")
root.geometry("1000x650")
root.minsize(850, 550)
root.configure(bg="#F5F3FA")

# Application colors
PURPLE = "#594477"
DARK_PURPLE = "#48335F"
HOVER_PURPLE = "#806A99"
LIGHT_PURPLE = "#EAE4F2"
BACKGROUND = "#F5F3FA"
WHITE = "#FFFFFF"
GRAY = "#777777"

# =====================================
# SIDEBAR
# =====================================

sidebar = tk.Frame(root, bg=PURPLE, width=225)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Application title
logo = tk.Label(
    sidebar,
    text="EventWise",
    font=("Arial", 24, "bold"),
    bg=PURPLE,
    fg=WHITE
)
logo.pack(pady=(35, 45))

# Navigation buttons
navigation = [
    "Dashboard",
    "My Events",
    "Create Event",
    "Budget Tracker",
    "Tasks"
]

for item in navigation:

    button = tk.Label(
        sidebar,
        text=item,
        font=("Arial", 12, "bold"),
        bg=DARK_PURPLE,
        fg=WHITE,
        anchor="w",
        padx=22,
        pady=16,
        cursor="hand2"
    )

    button.pack(fill="x", padx=12, pady=6)

    # Change button color when hovering
    button.bind(
        "<Enter>",
        lambda event, b=button: b.config(bg=HOVER_PURPLE)
    )

    button.bind(
        "<Leave>",
        lambda event, b=button: b.config(bg=DARK_PURPLE)
    )

# =====================================
# MAIN DASHBOARD AREA
# =====================================

main_area = tk.Frame(root, bg=BACKGROUND)
main_area.pack(side="right", fill="both", expand=True)

# Welcome heading
heading = tk.Label(
    main_area,
    text="Welcome to EventWise!",
    font=("Arial", 25, "bold"),
    bg=BACKGROUND,
    fg=PURPLE
)
heading.pack(anchor="w", padx=35, pady=(40, 5))

# Description
subtitle = tk.Label(
    main_area,
    text="Plan your events, manage your budget, and stay organized.",
    font=("Arial", 11),
    bg=BACKGROUND,
    fg=GRAY
)
subtitle.pack(anchor="w", padx=35, pady=(0, 30))

# =====================================
# OVERVIEW SECTION
# =====================================

overview_title = tk.Label(
    main_area,
    text="Your Overview",
    font=("Arial", 17, "bold"),
    bg=BACKGROUND,
    fg=PURPLE
)
overview_title.pack(anchor="w", padx=35, pady=10)

# Overview cards container
cards_frame = tk.Frame(main_area, bg=BACKGROUND)
cards_frame.pack(fill="x", padx=25, pady=10)

# Information displayed on dashboard cards
card_data = [
    ("Upcoming Events", "0"),
    ("Total Budget", "$0.00"),
    ("Tasks to Complete", "0")
]

for title, value in card_data:

    card = tk.Frame(
        cards_frame,
        bg=WHITE,
        padx=20,
        pady=25,
        highlightbackground=LIGHT_PURPLE,
        highlightthickness=1
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=8
    )

    tk.Label(
        card,
        text=title,
        font=("Arial", 11),
        bg=WHITE,
        fg=GRAY
    ).pack()

    tk.Label(
        card,
        text=value,
        font=("Arial", 23, "bold"),
        bg=WHITE,
        fg=PURPLE
    ).pack(pady=10)

# =====================================
# UPCOMING EVENTS SECTION
# =====================================

events_title = tk.Label(
    main_area,
    text="Upcoming Events",
    font=("Arial", 17, "bold"),
    bg=BACKGROUND,
    fg=PURPLE
)
events_title.pack(anchor="w", padx=35, pady=(30, 10))

events_box = tk.Frame(
    main_area,
    bg=WHITE,
    padx=20,
    pady=25
)
events_box.pack(fill="x", padx=35)

tk.Label(
    events_box,
    text="No events have been added yet.",
    font=("Arial", 11),
    bg=WHITE,
    fg=GRAY
).pack(anchor="w")

# =====================================
# RUN APPLICATION
# =====================================

root.mainloop()
