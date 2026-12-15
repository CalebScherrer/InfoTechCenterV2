
import tkinter as tk
from tkinter import ttk
from datetime import datetime

# ==========================================
# IMPORT VEHICLE SYSTEMS
# ==========================================

from Fuel import FuelSystem
from Weather import WeatherSystem
from Music import MusicSystem

# ==========================================
# COLORS
# ==========================================

BG = "#080D14"
BLUE = "#00CFFF"
WHITE = "#FFFFFF"
GRAY = "#8493A5"
PANEL = "#101D2A"

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("VOLT DRIVE")
root.geometry("1200x760")
root.minsize(900, 650)
root.configure(bg=BG)
root.resizable(True, True)

# ==========================================
# FULLSCREEN CONTROLS
# ==========================================

def toggle_fullscreen(event=None):

    root.attributes(
        "-fullscreen",
        not root.attributes("-fullscreen")
    )

root.bind("<F11>", toggle_fullscreen)

root.bind(
    "<Escape>",
    lambda event: root.attributes("-fullscreen", False)
)

# ==========================================
# MAIN CONTAINER
# ==========================================

main = tk.Frame(root, bg=BG)
main.pack(expand=True, fill="both")

# ==========================================
# LOADING SCREEN
# ==========================================

loading_frame = tk.Frame(main, bg=BG)
loading_frame.pack(expand=True, fill="both")

brand = tk.Label(
    loading_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 15, "bold"),
    fg=BLUE,
    bg=BG
)
brand.pack(pady=(130, 25))

loading_text = tk.Label(
    loading_frame,
    text="INITIALIZING SYSTEMS",
    font=("Arial", 24, "bold"),
    fg=WHITE,
    bg=BG
)
loading_text.pack(pady=10)

status = tk.Label(
    loading_frame,
    text="Preparing your vehicle...",
    font=("Arial", 12),
    fg=GRAY,
    bg=BG
)
status.pack(pady=10)

# Progress bar background
bar_bg = tk.Frame(
    loading_frame,
    bg="#1B2938",
    width=350,
    height=5
)
bar_bg.pack(pady=25)
bar_bg.pack_propagate(False)

# Progress bar fill
progress = tk.Frame(
    bar_bg,
    bg=BLUE,
    width=0,
    height=5
)
progress.pack(side="left")

percentage = tk.Label(
    loading_frame,
    text="0%",
    font=("Arial", 11),
    fg=BLUE,
    bg=BG
)
percentage.pack()

# ==========================================
# WELCOME SCREEN
# ==========================================

welcome_frame = tk.Frame(main, bg=BG)

tk.Label(
    welcome_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 13, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(65, 25))

welcome = tk.Label(
    welcome_frame,
    text="WELCOME BACK",
    font=("Arial", 34, "bold"),
    fg=WHITE,
    bg=BG
)
welcome.pack(pady=10)

driver = tk.Label(
    welcome_frame,
    text="Ready for the road, Driver.",
    font=("Arial", 16),
    fg=GRAY,
    bg=BG
)
driver.pack(pady=5)

# ==========================================
# DATE AND TIME
# ==========================================

time_label = tk.Label(
    welcome_frame,
    font=("Arial", 13),
    fg=GRAY,
    bg=BG
)
time_label.pack(pady=25)

def update_time():

    now = datetime.now()

    time_label.config(
        text=now.strftime("%A, %B %d  |  %I:%M %p")
    )

    root.after(1000, update_time)

update_time()

# ==========================================
# DASHBOARD
# ==========================================

dashboard = tk.Frame(main, bg=BG)

# Dashboard header
dashboard_header = tk.Frame(
    dashboard,
    bg=BG
)
dashboard_header.pack(
    fill="x",
    padx=20,
    pady=15
)

tk.Label(
    dashboard_header,
    text="V O L T  |  D R I V E",
    font=("Arial", 17, "bold"),
    fg=BLUE,
    bg=BG
).pack(side="left")

tk.Label(
    dashboard_header,
    text="VEHICLE DASHBOARD  |  ONLINE",
    font=("Arial", 9, "bold"),
    fg=GRAY,
    bg=BG
).pack(side="right")

# Divider
tk.Frame(
    dashboard,
    bg="#263546",
    height=2
).pack(fill="x", padx=20)

# ==========================================
# VEHICLE SYSTEM TABS
# ==========================================

style = ttk.Style()

style.theme_use("default")

style.configure(
    "TNotebook",
    background=BG,
    borderwidth=0
)

style.configure(
    "TNotebook.Tab",
    background="#101D2A",
    foreground=GRAY,
    padding=[25, 12],
    font=("Arial", 11, "bold")
)

style.map(
    "TNotebook.Tab",
    background=[("selected", BLUE)],
    foreground=[("selected", BG)]
)

# Notebook container
systems_notebook = ttk.Notebook(dashboard)

systems_notebook.pack(
    expand=True,
    fill="both",
    padx=15,
    pady=15
)

# ==========================================
# LOAD FUEL
# ==========================================

fuel_system = FuelSystem(systems_notebook)

systems_notebook.add(
    fuel_system.frame,
    text="FUEL"
)

# ==========================================
# LOAD WEATHER
# ==========================================

weather_system = WeatherSystem(systems_notebook)

systems_notebook.add(
    weather_system.frame,
    text="WEATHER"
)

# ==========================================
# LOAD MUSIC
# ==========================================

music_system = MusicSystem(systems_notebook)

systems_notebook.add(
    music_system.frame,
    text="MUSIC"
)

# ==========================================
# START DRIVE
# ==========================================

def start_drive():

    welcome_frame.pack_forget()

    dashboard.pack(
        expand=True,
        fill="both"
    )

# Start button
start_button = tk.Button(
    welcome_frame,
    text="   START DRIVE   ",
    font=("Arial", 13, "bold"),
    fg=BG,
    bg=BLUE,
    activebackground=WHITE,
    activeforeground=BG,
    relief="flat",
    cursor="hand2",
    command=start_drive,
    padx=20,
    pady=12
)
start_button.pack(pady=30)

# ==========================================
# FOOTER
# ==========================================

tk.Label(
    welcome_frame,
    text="DRIVE SMART  •  DRIVE SAFE",
    font=("Arial", 9, "bold"),
    fg="#435366",
    bg=BG
).pack(side="bottom", pady=20)

# ==========================================
# LOADING ANIMATION
# ==========================================

current_progress = 0

def load():

    global current_progress

    if current_progress <= 100:

        width = int(350 * current_progress / 100)

        progress.config(width=width)
        percentage.config(text=f"{current_progress}%")

        if current_progress < 30:
            status.config(text="Checking vehicle systems...")

        elif current_progress < 65:
            status.config(text="Initializing dashboard...")

        elif current_progress < 90:
            status.config(text="Preparing your experience...")

        else:
            status.config(text="Ready to go!")

        current_progress += 2

        root.after(40, load)

    else:

        loading_frame.pack_forget()

        welcome_frame.pack(
            expand=True,
            fill="both"
        )

# ==========================================
# START APPLICATION
# ==========================================

root.after(500, load)

root.mainloop()
