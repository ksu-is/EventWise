
import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime

# ==========================================================
# EVENTWISE - COLORFUL PASTEL EDITION
# ==========================================================

BG = "#F9F7FC"
PINK = "#F7B8D0"
PINK_DARK = "#D96F9B"
LAVENDER = "#D9CBF5"
PURPLE = "#8466B3"
BLUE = "#B9DDF7"
MINT = "#C5E9D8"
YELLOW = "#FFE8A8"
WHITE = "#FFFFFF"
TEXT = "#40364F"
GRAY = "#91899D"
RED = "#E88B9D"
GREEN = "#70B99A"

FONT_HEADING = "Playfair Display"
FONT_BODY = "Poppins"

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "eventwise_data.json"
)


class EventWise:

    def __init__(self, root):
        self.root = root
        self.root.title("EventWise ✨")
        self.root.geometry("1250x820")
        self.root.minsize(900, 600)
        self.root.configure(bg=BG)

        self.events = []
        self.tasks = []
        self.expenses = []

        self.load_data()

        self.current_page = "Dashboard"

        self.create_layout()
        self.show_page("Dashboard")

    # ======================================================
    # DATA
    # ======================================================

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as file:
                    data = json.load(file)

                self.events = data.get("events", [])
                self.tasks = data.get("tasks", [])
                self.expenses = data.get("expenses", [])

            except (json.JSONDecodeError, OSError):
                self.events = []
                self.tasks = []
                self.expenses = []

    def save_data(self):
        data = {
            "events": self.events,
            "tasks": self.tasks,
            "expenses": self.expenses
        }

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def parse_money(self, value):
        cleaned_value = value.strip()
        cleaned_value = cleaned_value.replace("$", "")
        cleaned_value = cleaned_value.replace(",", "")

        return float(cleaned_value)

    # ======================================================
    # MAIN LAYOUT
    # ======================================================

    def create_layout(self):

        # SIDEBAR

        self.sidebar = tk.Frame(
            self.root,
            bg="#F0E9FC",
            width=245
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        logo = tk.Label(
            self.sidebar,
            text="EventWise",
            bg="#F0E9FC",
            fg=PURPLE,
            font=(FONT_HEADING, 27, "bold")
        )
        logo.pack(anchor="w", padx=25, pady=(35, 0))

        tk.Label(
            self.sidebar,
            text="MAKE EVERY MOMENT COUNT ✨",
            bg="#F0E9FC",
            fg=PINK_DARK,
            font=(FONT_BODY, 8, "bold")
        ).pack(anchor="w", padx=27, pady=(4, 35))

        tk.Label(
            self.sidebar,
            text="WORKSPACE",
            bg="#F0E9FC",
            fg=GRAY,
            font=(FONT_BODY, 9, "bold")
        ).pack(anchor="w", padx=27, pady=(0, 12))

        self.nav_buttons = {}

        navigation = [
            ("Dashboard", "⌂"),
            ("My Events", "♡"),
            ("Create Event", "＋"),
            ("Budget Tracker", "$"),
            ("Tasks", "✓")
        ]

        for page, symbol in navigation:
            self.create_nav_button(page, symbol)

        tk.Frame(
            self.sidebar,
            bg="#DCD1EE",
            height=1
        ).pack(fill="x", padx=22, pady=25)

        tk.Label(
            self.sidebar,
            text="YOUR EVENT STUDIO",
            bg="#F0E9FC",
            fg=PURPLE,
            font=(FONT_BODY, 10, "bold")
        ).pack(anchor="w", padx=27)

        tk.Label(
            self.sidebar,
            text="Dream it.\nPlan it.\nCelebrate it. 💗",
            bg="#F0E9FC",
            fg=GRAY,
            font=(FONT_HEADING, 15, "italic"),
            justify="left"
        ).pack(anchor="w", padx=27, pady=12)

        tk.Label(
            self.sidebar,
            text="EVENTWISE • VERSION 2.0",
            bg="#F0E9FC",
            fg=GRAY,
            font=(FONT_BODY, 8)
        ).pack(side="bottom", pady=25)

        # MAIN CONTENT AREA

        self.main_area = tk.Frame(
            self.root,
            bg=BG
        )
        self.main_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        # SCROLLABLE CANVAS

        self.canvas = tk.Canvas(
            self.main_area,
            bg=BG,
            highlightthickness=0,
            borderwidth=0
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        # VERTICAL SCROLLBAR

        self.scrollbar = tk.Scrollbar(
            self.main_area,
            orient="vertical",
            command=self.canvas.yview
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        # FRAME INSIDE CANVAS

        self.scrollable_frame = tk.Frame(
            self.canvas,
            bg=BG
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.scrollable_frame,
            anchor="nw"
        )

       
        # UPDATE SCROLL REGION WHEN CONTENT CHANGES

        self.scrollable_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        # KEEP CONTENT THE SAME WIDTH AS THE CANVAS

        self.canvas.bind(
            "<Configure>",
            self.resize_scrollable_frame
        )

        # MAC TRACKPAD AND MOUSE WHEEL SUPPORT

        self.canvas.bind_all(
            "<MouseWheel>",
            self._on_mousewheel
        )

        # LINUX MOUSE WHEEL SUPPORT

        self.canvas.bind_all(
            "<Button-4>",
            self._on_mousewheel
        )

        self.canvas.bind_all(
            "<Button-5>",
            self._on_mousewheel
        )

        # KEYBOARD ARROW SCROLLING

        self.canvas.bind_all(
            "<Down>",
            self._on_arrow_scroll
        )

        self.canvas.bind_all(
            "<Up>",
            self._on_arrow_scroll
        )

        # PAGE CONTENT

        self.page_container = tk.Frame(
            self.scrollable_frame,
            bg=BG
        )

        self.page_container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=25
        )

    
    # ======================================================
    # SCROLLING FUNCTIONS
    # ======================================================

    def update_scroll_region(self, event=None):
        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_scrollable_frame(self, event):
        self.canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    def _on_mousewheel(self, event):

        if getattr(event, "num", None) == 4:
            direction = -1

        elif getattr(event, "num", None) == 5:
            direction = 1

        else:
            delta = getattr(event, "delta", 0)

            if delta == 0:
                return

            direction = -1 if delta > 0 else 1

        self.canvas.yview_scroll(direction, "units")

        return "break"

    def _on_arrow_scroll(self, event):

        # Don't interfere with typing in text fields

        widget_class = event.widget.winfo_class()

        if widget_class in (
            "Entry",
            "Text",
            "TEntry",
            "TCombobox",
            "Spinbox"
        ):
            return

        if event.keysym == "Down":
            self.canvas.yview_scroll(1, "units")

        elif event.keysym == "Up":
            self.canvas.yview_scroll(-1, "units")

        return "break"

    

    # ======================================================
    # NAVIGATION
    # ======================================================

    def create_nav_button(self, page, symbol):

        button = tk.Label(
            self.sidebar,
            text=f"  {symbol}     {page}",
            bg="#F0E9FC",
            fg=TEXT,
            font=(FONT_BODY, 11, "bold"),
            anchor="w",
            padx=18,
            pady=15,
            cursor="hand2"
        )

        button.pack(fill="x", padx=13, pady=3)

        button.bind(
            "<Button-1>",
            lambda event, p=page: self.show_page(p)
        )

        button.bind(
            "<Enter>",
            lambda event, b=button, p=page:
            self.nav_hover(b, p, True)
        )

        button.bind(
            "<Leave>",
            lambda event, b=button, p=page:
            self.nav_hover(b, p, False)
        )

        self.nav_buttons[page] = button

    def nav_hover(self, button, page, hovering):

        if page == self.current_page:
            button.configure(bg=WHITE, fg=PURPLE)

        elif hovering:
            button.configure(bg="#E8DDF8", fg=PURPLE)

        else:
            button.configure(bg="#F0E9FC", fg=TEXT)

    # ======================================================
    # DESIGN HELPERS
    # ======================================================

    def clear_page(self):

        for widget in self.page_container.winfo_children():
            widget.destroy()

    def heading(self, title, subtitle):

        tk.Label(
            self.page_container,
            text=title,
            bg=BG,
            fg=TEXT,
            font=(FONT_HEADING, 30, "bold")
        ).pack(anchor="w")

        tk.Label(
            self.page_container,
            text=subtitle,
            bg=BG,
            fg=GRAY,
            font=(FONT_BODY, 10)
        ).pack(anchor="w", pady=(5, 22))

    def card(self, parent, color=WHITE):

        return tk.Frame(
            parent,
            bg=color,
            highlightbackground="#EEE7F4",
            highlightthickness=1,
            bd=0
        )

    def button(self, parent, text, command,
               color=PURPLE, width=20):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg=WHITE,
            activebackground=PINK_DARK,
            activeforeground=WHITE,
            font=(FONT_BODY, 10, "bold"),
            relief="flat",
            bd=0,
            padx=16,
            pady=11,
            cursor="hand2",
            width=width
        )

    def field(self, parent, label, default=""):

        tk.Label(
            parent,
            text=label,
            bg=WHITE,
            fg=TEXT,
            font=(FONT_BODY, 9, "bold")
        ).pack(anchor="w", pady=(9, 5))

        entry = tk.Entry(
            parent,
            font=(FONT_BODY, 10),
            bg="#FAF8FD",
            fg=TEXT,
            insertbackground=PURPLE,
            relief="flat",
            highlightthickness=1,
            highlightbackground="#E8DFF2",
            highlightcolor=PURPLE
        )

        entry.pack(fill="x", ipady=10)

        if default:
            entry.insert(0, default)

        return entry

    def section_title(self, parent, title):

        tk.Label(
            parent,
            text=title,
            bg=WHITE,
            fg=TEXT,
            font=(FONT_HEADING, 17, "bold")
        ).pack(anchor="w", padx=20, pady=(18, 12))

    # ======================================================
    # PAGE NAVIGATION
    # ======================================================

    def show_page(self, page):

        self.current_page = page
        self.clear_page()

        for name, button in self.nav_buttons.items():

            if name == page:
                button.configure(bg=WHITE, fg=PURPLE)

            else:
                button.configure(bg="#F0E9FC", fg=TEXT)

        pages = {
            "Dashboard": self.show_dashboard,
            "My Events": self.show_events,
            "Create Event": self.show_create_event,
            "Budget Tracker": self.show_budget,
            "Tasks": self.show_tasks
        }

        pages[page]()

        # RESET SCROLL POSITION WHEN CHANGING PAGES

        self.root.update_idletasks()
        self.update_scroll_region()
        self.canvas.yview_moveto(0)

    # ======================================================
    # DASHBOARD
    # ======================================================

    def show_dashboard(self):

        self.heading(
            "Hello, Event Planner! ♡",
            "A little organization makes every celebration magical."
        )

        # WELCOME BANNER

        banner = tk.Frame(
            self.page_container,
            bg="#EADFFC",
            height=125
        )

        banner.pack(fill="x", pady=(0, 22))
        banner.pack_propagate(False)

        banner_text = tk.Frame(
            banner,
            bg="#EADFFC"
        )

        banner_text.pack(
            side="left",
            padx=25,
            pady=20
        )

        tk.Label(
            banner_text,
            text="Let's make something unforgettable!",
            bg="#EADFFC",
            fg=PURPLE,
            font=(FONT_HEADING, 20, "bold")
        ).pack(anchor="w")

        tk.Label(
            banner_text,
            text="Your events, budgets and to-do lists all in one place.",
            bg="#EADFFC",
            fg=TEXT,
            font=(FONT_BODY, 9)
        ).pack(anchor="w", pady=6)

        tk.Label(
            banner,
            text="✿  ♡  ✧",
            bg="#EADFFC",
            fg=PINK_DARK,
            font=(FONT_HEADING, 29, "bold")
        ).pack(side="right", padx=30)

        # STATISTICS

        total_events = len(self.events)
        total_tasks = len(self.tasks)

        completed = sum(
            1 for task in self.tasks
            if task.get("completed", False)
        )

        total_budget = sum(
            float(event.get("budget", 0))
            for event in self.events
        )

        stats = [
            ("♡", "TOTAL EVENTS", total_events, PINK),
            ("✧", "TOTAL TASKS", total_tasks, BLUE),
            ("✓", "COMPLETED", completed, MINT),
            ("$", "TOTAL BUDGET", f"${total_budget:,.0f}", YELLOW)
        ]

        stat_frame = tk.Frame(
            self.page_container,
            bg=BG
        )

        stat_frame.pack(fill="x")

        for i, (symbol, label, value, color) in enumerate(stats):

            stat = self.card(stat_frame)

            stat.grid(
                row=0,
                column=i,
                sticky="nsew",
                padx=6
            )

            stat_frame.columnconfigure(i, weight=1)

            tk.Label(
                stat,
                text=symbol,
                bg=color,
                fg=PURPLE,
                font=(FONT_BODY, 17, "bold"),
                width=3,
                pady=5
            ).pack(anchor="w", padx=15, pady=(15, 8))

            tk.Label(
                stat,
                text=label,
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 8, "bold")
            ).pack(anchor="w", padx=15)

            tk.Label(
                stat,
                text=str(value),
                bg=WHITE,
                fg=TEXT,
                font=(FONT_HEADING, 22, "bold")
            ).pack(anchor="w", padx=15, pady=(3, 15))

        # LOWER DASHBOARD

        lower = tk.Frame(
            self.page_container,
            bg=BG
        )

        lower.pack(
            fill="both",
            expand=True,
            pady=22
        )

        events_card = self.card(lower)

        events_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        self.section_title(
            events_card,
            "Upcoming Events ♡"
        )

        if self.events:

            for event in self.events[-4:]:

                tk.Label(
                    events_card,
                    text=f"✿  {event.get('name', 'Untitled Event')}",
                    bg=WHITE,
                    fg=PURPLE,
                    font=(FONT_BODY, 10, "bold"),
                    anchor="w"
                ).pack(fill="x", padx=20, pady=6)

                tk.Label(
                    events_card,
                    text=f"      {event.get('date', 'Date not set')}",
                    bg=WHITE,
                    fg=GRAY,
                    font=(FONT_BODY, 8),
                    anchor="w"
                ).pack(fill="x", padx=20, pady=(0, 8))

        else:

            tk.Label(
                events_card,
                text="No events yet! ♡",
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 10)
            ).pack(anchor="w", padx=20, pady=10)

            self.button(
                events_card,
                "+ PLAN AN EVENT",
                lambda: self.show_page("Create Event"),
                PINK_DARK,
                19
            ).pack(anchor="w", padx=20, pady=10)

        tasks_card = self.card(lower)

        tasks_card.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        self.section_title(
            tasks_card,
            "Your To-Do List ✨"
        )

        if self.tasks:

            for task in self.tasks[-5:]:

                symbol = "✓" if task.get("completed") else "○"

                tk.Label(
                    tasks_card,
                    text=f"{symbol}  {task.get('name', '')}",
                    bg=WHITE,
                    fg=GREEN if task.get("completed") else TEXT,
                    font=(FONT_BODY, 9),
                    anchor="w"
                ).pack(fill="x", padx=20, pady=9)

        else:

            tk.Label(
                tasks_card,
                text="Your task list is waiting for you!",
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 10)
            ).pack(anchor="w", padx=20, pady=10)

            self.button(
                tasks_card,
                "+ ADD A TASK",
                lambda: self.show_page("Tasks"),
                PURPLE,
                19
            ).pack(anchor="w", padx=20, pady=10)

    # ======================================================
    # CREATE EVENT
    # ======================================================

    def show_create_event(self):

        self.heading(
            "Create an Event ✨",
            "Every great celebration starts with a little planning."
        )

        main_card = self.card(self.page_container)
        main_card.pack(fill="both", expand=True)

        self.section_title(
            main_card,
            "Tell us about your event"
        )

        form = tk.Frame(
            main_card,
            bg=WHITE
        )

        form.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )

        self.event_name = self.field(
            form,
            "EVENT NAME *"
        )

        self.event_date = self.field(
            form,
            "EVENT DATE (MM/DD/YYYY)"
        )

        self.event_location = self.field(
            form,
            "LOCATION"
        )

        self.event_type = self.field(
            form,
            "EVENT TYPE"
        )

        self.event_budget = self.field(
            form,
            "ESTIMATED BUDGET ($)"
        )

        self.event_description = self.field(
            form,
            "DESCRIPTION"
        )

        self.button(
            form,
            "♡   SAVE MY EVENT   ♡",
            self.save_event,
            PINK_DARK,
            28
        ).pack(anchor="w", pady=22, ipady=5)

    def save_event(self):

        name = self.event_name.get().strip()
        date = self.event_date.get().strip()
        location = self.event_location.get().strip()
        event_type = self.event_type.get().strip()
        budget = self.event_budget.get().strip()
        description = self.event_description.get().strip()

        if not name:
            messagebox.showwarning(
                "Missing Information",
                "Please enter an event name."
            )
            return

        # VALIDATE EVENT DATE

        if date:
            try:
                datetime.strptime(date, "%m/%d/%Y")

            except ValueError:
                messagebox.showwarning(
                    "Invalid Date",
                    "Please enter a valid date in MM/DD/YYYY format.\n\n"
                    "Example: 06/20/2027"
                )
                return

        try:
            budget_value = self.parse_money(budget) if budget else 0
            if budget_value < 0:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Invalid Budget",
                "Please enter a valid budget."
            )
            return

        event = {
            "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
            "name": name,
            "date": date,
            "location": location,
            "type": event_type,
            "budget": budget_value,
            "description": description
        }

        self.events.append(event)
        self.save_data()

        messagebox.showinfo(
            "Event Saved! ♡",
            f"{name} has been added to your events!"
        )

        self.show_events()
        self.show_page("My Events")

    # ======================================================
    # MY EVENTS
    # ======================================================

    def show_events(self):

        self.heading(
            "My Events ♡",
            "All your special occasions, organized in one place."
        )

        self.button(
            self.page_container,
            "+ CREATE NEW EVENT",
            lambda: self.show_page("Create Event"),
            PINK_DARK
        ).pack(anchor="w", pady=(0, 18))

        if not self.events:

            empty = self.card(self.page_container)
            empty.pack(fill="both", expand=True)

            tk.Label(
                empty,
                text="♡",
                bg=WHITE,
                fg=PINK,
                font=(FONT_HEADING, 50)
            ).pack(pady=(60, 5))

            tk.Label(
                empty,
                text="Your event story starts here!",
                bg=WHITE,
                fg=PURPLE,
                font=(FONT_HEADING, 20, "bold")
            ).pack(pady=5)

            tk.Label(
                empty,
                text="Create your first event and start planning.",
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 10)
            ).pack(pady=5)

            return

        colors = [PINK, LAVENDER, BLUE, MINT, YELLOW]

        for i, event in enumerate(reversed(self.events)):

            color = colors[i % len(colors)]

            event_card = self.card(self.page_container)
            event_card.pack(fill="x", pady=7)

            accent = tk.Frame(
                event_card,
                bg=color,
                width=9
            )

            accent.pack(side="left", fill="y")

            details = tk.Frame(
                event_card,
                bg=WHITE
            )

            details.pack(
                side="left",
                fill="both",
                expand=True,
                padx=18,
                pady=13
            )

            tk.Label(
                details,
                text=f"♡  {event.get('name', 'Untitled Event')}",
                bg=WHITE,
                fg=PURPLE,
                font=(FONT_HEADING, 17, "bold")
            ).pack(anchor="w")

            tk.Label(
                details,
                text=(
                    f"DATE: {event.get('date', 'Not set')}     "
                    f"LOCATION: {event.get('location', 'Not set')}"
                ),
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 8)
            ).pack(anchor="w", pady=5)

            tk.Label(
                details,
                text=(
                    f"TYPE: {event.get('type', 'Not specified')}     "
                    f"BUDGET: ${float(event.get('budget', 0)):,.2f}"
                ),
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 8)
            ).pack(anchor="w")
            tk.Button(
                event_card,
                text="EDIT",
                command=lambda e=event: self.edit_event(e),
                bg="#E8DDF8",
                fg=PURPLE,
                relief="flat",
                font=(FONT_BODY, 8, "bold"),
                padx=12,
                pady=8,
                cursor="hand2"
            ).pack(side="right", padx=5, pady=18)
            tk.Button(
                event_card,
                text="DELETE",
                command=lambda e=event: self.delete_event(e),
                bg="#FCE5EB",
                fg=RED,
                relief="flat",
                font=(FONT_BODY, 8, "bold"),
                padx=12,
                pady=8,
                cursor="hand2"
            ).pack(side="right", padx=18, pady=18)

    def edit_event(self, event):

        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Event ♡")
        edit_window.geometry("520x760")
        edit_window.configure(bg=BG)
        edit_window.transient(self.root)
        edit_window.grab_set()

        tk.Label(
            edit_window,
            text="Edit Your Event ✨",
            bg=BG,
            fg=PURPLE,
            font=(FONT_HEADING, 24, "bold")
        ).pack(pady=(20, 5))

        tk.Label(
            edit_window,
            text="Update your event details below.",
            bg=BG,
            fg=GRAY,
            font=(FONT_BODY, 10)
        ).pack(pady=(0, 15))

        form = tk.Frame(edit_window, bg=WHITE)
        form.pack(fill="both", expand=True, padx=25, pady=10)

        def create_edit_field(label, value):

            tk.Label(
                form,
                text=label,
                bg=WHITE,
                fg=TEXT,
                font=(FONT_BODY, 9, "bold")
            ).pack(anchor="w", pady=(10, 5))

            entry = tk.Entry(
                form,
                font=(FONT_BODY, 10),
                bg="#FAF8FD",
                fg=TEXT,
                relief="flat",
                highlightthickness=1,
                highlightbackground="#E8DFF2",
                highlightcolor=PURPLE
            )

            entry.pack(fill="x", ipady=9)
            entry.insert(0, str(value))

            return entry

        name_entry = create_edit_field(
            "EVENT NAME",
            event.get("name", "")
        )

        date_entry = create_edit_field(
            "EVENT DATE (MM/DD/YYYY)",
            event.get("date", "")
        )

        location_entry = create_edit_field(
            "LOCATION",
            event.get("location", "")
        )

        type_entry = create_edit_field(
            "EVENT TYPE",
            event.get("type", "")
        )

        budget_entry = create_edit_field(
            "ESTIMATED BUDGET ($)",
            event.get("budget", 0)
        )

        description_entry = create_edit_field(
            "DESCRIPTION",
            event.get("description", "")
        )

        def save_changes():

            name = name_entry.get().strip()
            date = date_entry.get().strip()
            location = location_entry.get().strip()
            event_type = type_entry.get().strip()
            budget = budget_entry.get().strip()
            description = description_entry.get().strip()

            if not name:
                messagebox.showwarning(
                    "Missing Information",
                    "Please enter an event name.",
                    parent=edit_window
                )
                return

            try:
                budget_value = (
                    float(budget.replace(",", "").replace("$", ""))
                    if budget else 0
                )

                if budget_value < 0:
                    raise ValueError

            except ValueError:
                messagebox.showwarning(
                    "Invalid Budget",
                    "Please enter a valid budget.",
                    parent=edit_window
                )
                return

            event["name"] = name
            event["date"] = date
            event["location"] = location
            event["type"] = event_type
            event["budget"] = budget_value
            event["description"] = description

            self.save_data()

            edit_window.destroy()

            messagebox.showinfo(
                "Event Updated! ♡",
                f"{name} has been updated."
            )

            self.show_page("My Events")

        tk.Button(
            form,
            text="♡  SAVE CHANGES  ♡",
            command=save_changes,
            bg=PINK_DARK,
            fg=WHITE,
            activebackground=PURPLE,
            activeforeground=WHITE,
            font=(FONT_BODY, 10, "bold"),
            relief="flat",
            padx=15,
            pady=12,
            cursor="hand2"
        ).pack(anchor="w", pady=22)

        
    
    def delete_event(self, event):

        confirm = messagebox.askyesno(
            "Delete Event?",
            f"Are you sure you want to delete '{event.get('name', 'this event')}'?\n\n"
            "Any expenses connected to this event will also be deleted."
        )

        if not confirm:
            return

        # Get the event's unique ID
        event_id = event.get("id")

        # Remove the selected event
        self.events = [
            saved_event
            for saved_event in self.events
            if saved_event.get("id") != event_id
        ]

        # Remove expenses connected to this event
        self.expenses = [
            expense
            for expense in self.expenses
            if expense.get("event") != event.get("name")
            and expense.get("event_id") != event_id
        ]

        # Save updated data
        self.save_data()

        # Refresh the events page
        self.show_page("My Events")

        messagebox.showinfo(
            "Event Deleted! ♡",
            f"{event.get('name', 'Your event')} was successfully deleted."
        )



    # ======================================================
    # BUDGET TRACKER
    # ======================================================

    def show_budget(self):

        self.heading(
            "Budget Tracker $",
            "Keep your spending organized and your events on budget."
        )

        total_budget = sum(
            float(event.get("budget", 0))
            for event in self.events
        )

        total_expenses = sum(
            float(expense.get("amount", 0))
            for expense in self.expenses
        )

        remaining = total_budget - total_expenses

        summary = tk.Frame(
            self.page_container,
            bg=BG
        )

        summary.pack(fill="x")

        values = [
            ("TOTAL BUDGET", f"${total_budget:,.2f}", LAVENDER),
            ("TOTAL SPENT", f"${total_expenses:,.2f}", PINK),
            ("REMAINING", f"${remaining:,.2f}", MINT)
        ]

        for i, (title, value, color) in enumerate(values):

            box = self.card(summary)

            box.grid(
                row=0,
                column=i,
                sticky="nsew",
                padx=6
            )

            summary.columnconfigure(i, weight=1)

            tk.Label(
                box,
                text=title,
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 8, "bold")
            ).pack(anchor="w", padx=17, pady=(18, 5))

            tk.Label(
                box,
                text=value,
                bg=WHITE,
                fg=PURPLE,
                font=(FONT_HEADING, 21, "bold")
            ).pack(anchor="w", padx=17, pady=(0, 18))

        # SPENDING PROGRESS

        progress_card = self.card(self.page_container)
        progress_card.pack(fill="x", pady=18)

        self.section_title(
            progress_card,
            "Spending Overview ✨"
        )

        percentage = (
            min(total_expenses / total_budget, 1)
            if total_budget > 0 else 0
        )

        tk.Label(
            progress_card,
            text=f"{percentage * 100:.1f}% of your total event budget spent",
            bg=WHITE,
            fg=TEXT,
            font=(FONT_BODY, 9)
        ).pack(anchor="w", padx=20, pady=5)

        progress = tk.Canvas(
            progress_card,
            height=17,
            bg="#F0EAF7",
            highlightthickness=0
        )

        progress.pack(
            fill="x",
            padx=20,
            pady=(5, 20)
        )

        progress.update_idletasks()

        width = progress.winfo_width()

        progress.create_rectangle(
            0, 0, width * percentage, 17,
            fill=PINK_DARK,
            outline=""
        )

       
        # ADD EXPENSE

        form_card = self.card(self.page_container)
        form_card.pack(fill="x", pady=(0, 18))

        self.section_title(
            form_card,
            "Add New Expense ✨"
        )

        form = tk.Frame(
            form_card,
            bg=WHITE
        )

        form.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        self.expense_name = self.field(
            form,
            "EXPENSE DESCRIPTION"
        )

        self.expense_amount = self.field(
            form,
            "AMOUNT ($)"
        )

        self.expense_event = self.field(
            form,
            "RELATED EVENT"
        )
        self.button(
            form,
            "+ ADD EXPENSE",
            self.add_expense,
            PINK
        ).pack(anchor="w", pady=15)
       
        
        # EXPENSE HISTORY

        history = self.card(self.page_container)
        history.pack(fill="both", expand=True, pady=(0, 20))

        self.section_title(
            history,
            "Expense History ♡"
        )

        if self.expenses:

            for expense in reversed(self.expenses):

                row = tk.Frame(history, bg=WHITE)
                row.pack(fill="x", padx=15, pady=6)

                paid_var = tk.BooleanVar(
                    value=expense.get("paid", False)
                )

                tk.Checkbutton(
                    row,
                    text="Paid",
                    variable=paid_var,
                    command=lambda e=expense, v=paid_var:
                        self.toggle_expense_paid(e, v.get()),
                    bg=WHITE,
                    fg=PURPLE,
                    activebackground=WHITE,
                    font=(FONT_BODY, 9)
                ).pack(side="left", padx=5)

                tk.Label(
                    row,
                    text=(
                        f"{expense.get('name', 'Expense')} | "
                        f"{expense.get('event', 'General')} | "
                        f"${float(expense.get('amount', 0)):,.2f}"
                    ),
                    bg=WHITE,
                    fg=TEXT,
                    font=(FONT_BODY, 9),
                    anchor="w"
                ).pack(side="left", fill="x", expand=True)

                tk.Button(
                    row,
                    text="Delete",
                    command=lambda e=expense:
                        self.delete_expense(e),
                    bg=PINK,
                    fg=WHITE,
                    relief="flat",
                    font=(FONT_BODY, 8, "bold"),
                    padx=10
                ).pack(side="right", padx=5)

        else:

            tk.Label(
                history,
                text="No expenses recorded yet.",
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 9)
            ).pack(anchor="w", padx=20, pady=10)

       

    
    # ======================================================
    # TASK MANAGER
    # ======================================================

    def show_tasks(self):

        self.heading(
            "My Tasks ✓",
            "Little steps make big celebrations happen."
        )

        add_card = self.card(self.page_container)
        add_card.pack(fill="x", pady=(0, 18))

        self.section_title(
            add_card,
            "Add a New Task"
        )

        form = tk.Frame(
            add_card,
            bg=WHITE
        )

        form.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )



        self.task_name = self.field(
            form,
            "TASK DESCRIPTION"
        )

        self.task_due = self.field(
            form,
            "DUE DATE"
        )

        self.task_event = self.field(
            form,
            "RELATED EVENT"
        )

        self.button(
            form,
            "+ ADD TASK",
            self.add_task,
            PURPLE
        ).pack(anchor="w", pady=15)

        task_card = self.card(self.page_container)
        task_card.pack(fill="both", expand=True)

        self.section_title(
            task_card,
            "Your To-Do List ♡"
        )
        # Task completion progress
        total_tasks = len(self.tasks)

        completed_tasks = sum(
            1 for task in self.tasks
            if task.get("completed", False)
        )

        progress = (
            completed_tasks / total_tasks
            if total_tasks > 0 else 0
        )

        progress_frame = tk.Frame(
            task_card,
            bg=WHITE
        )

        progress_frame.pack(
            fill="x",
            padx=20,
            pady=(5, 15)
        )

        tk.Label(
            progress_frame,
            text=f"{completed_tasks} of {total_tasks} tasks completed ({int(progress * 100)}%)",
            bg=WHITE,
            fg=TEXT,
            font=(FONT_BODY, 9, "bold")
        ).pack(anchor="w", pady=(0, 8))

        progress_bar = tk.Canvas(
            progress_frame,
            height=14,
            bg="#F0EAF7",
            highlightthickness=0
        )

        progress_bar.pack(fill="x")

        progress_bar.update_idletasks()

        progress_bar.create_rectangle(
            0,
            0,
            progress_bar.winfo_width() * progress,
            14,
            fill=PINK,
            outline=""
        )
        if not self.tasks:

            tk.Label(
                task_card,
                text="Nothing on your list yet. Enjoy the moment! ♡",
                bg=WHITE,
                fg=GRAY,
                font=(FONT_BODY, 10)
            ).pack(anchor="w", padx=20, pady=15)

            return

        for task in self.tasks:

            row = tk.Frame(
                task_card,
                bg="#FAF8FD",
                highlightbackground="#F0EAF7",
                highlightthickness=1
            )

            row.pack(
                fill="x",
                padx=15,
                pady=5
            )

            completed = tk.BooleanVar(
                value=task.get("completed", False)
            )

            checkbox = tk.Checkbutton(
                row,
                text=task.get("name", ""),
                variable=completed,
                command=lambda t=task, v=completed:
                self.toggle_task(t, v),
                bg="#FAF8FD",
                fg=GREEN if task.get("completed") else TEXT,
                activebackground="#FAF8FD",
                font=(FONT_BODY, 9),
                anchor="w",
                cursor="hand2"
            )

            checkbox.pack(
                side="left",
                fill="x",
                expand=True,
                padx=10,
                pady=9
            )

            tk.Label(
                row,
                text=f"Due: {task.get('due', 'N/A')}",
                bg="#FAF8FD",
                fg=GRAY,
                font=(FONT_BODY, 8)
            ).pack(side="left", padx=10)

            tk.Button(
                row,
                text="DELETE",
                command=lambda t=task: self.delete_task(t),
                bg="#FCE5EB",
                fg=RED,
                relief="flat",
                font=(FONT_BODY, 8, "bold"),
                padx=10,
                pady=6,
                cursor="hand2"
            ).pack(side="right", padx=10)
        
    def add_expense(self):

        name = self.expense_name.get().strip()
        amount = self.expense_amount.get().strip().replace(",", "")
        event = self.expense_event.get().strip()

        if not name or not amount:
            messagebox.showwarning(
                "Missing Information",
                "Please enter an expense description and amount."
            )
            return

        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Invalid Amount",
                "Please enter a valid amount greater than zero."
            )
            return

        expense = {
            "name": name,
            "amount": amount,
            "event": event if event else "General",
            "paid": False
        }

        self.expenses.append(expense)
        self.save_data()

        messagebox.showinfo(
            "Expense Added!",
            "Your expense was successfully saved."
        )

        self.show_budget()

   
    def delete_expense(self, expense):

        confirm = messagebox.askyesno(
            "Delete Expense?",
            f"Are you sure you want to delete '{expense.get('name', 'this expense')}'?"
        )

        if not confirm:
            return

        if expense in self.expenses:
            self.expenses.remove(expense)

        self.save_data()

        self.clear_page()
        self.show_budget()


    def add_task(self):

        name = self.task_name.get().strip()
        due = self.task_due.get().strip()
        event = self.task_event.get().strip()

        # CHECK TASK DESCRIPTION

        if not name:
            messagebox.showwarning(
                "Missing Task",
                "Please enter a task description."
            )
            return

        # VALIDATE TASK DUE DATE

        if due:
            try:
                datetime.strptime(due, "%m/%d/%Y")

            except ValueError:
                messagebox.showwarning(
                    "Invalid Due Date",
                    "Please enter a valid date in MM/DD/YYYY format.\n\n"
                    "Example: 06/15/2027"
                )
                return

        # SAVE TASK

        self.tasks.append({
            "name": name,
            "due": due or "No due date",
            "event": event or "General",
            "completed": False
        })

        self.save_data()

        messagebox.showinfo(
            "Task Added!",
            "Your task has been added."
        )

        self.show_page("Tasks")


    def toggle_task(self, task, variable):

        task["completed"] = variable.get()
        self.save_data()

    def delete_task(self, task):

        confirm = messagebox.askyesno(
            "Delete Task",
            "Are you sure you want to delete this task?"
        )

        if confirm:
            self.tasks.remove(task)
            self.save_data()
            self.show_page("Tasks")


# ==========================================================
# START EVENTWISE
# ==========================================================

if __name__ == "__main__":

    root = tk.Tk()
    app = EventWise(root)
    root.mainloop()
