
import tkinter as tk
from datetime import datetime

from Fuel import FuelSystem
from Weather import WeatherSystem

# ==========================================
# VOLT DRIVE - MAIN APPLICATION
# ==========================================

BG = "#080D14"
BLUE = "#00CFFF"
WHITE = "#FFFFFF"
GRAY = "#8493A5"
PANEL = "#101D2A"

root = tk.Tk()
root.title("VOLT DRIVE")
root.geometry("1200x760")
root.minsize(1050, 650)
root.configure(bg=BG)
root.resizable(True, True)

# ==========================================
# FULLSCREEN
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
# WELCOME SCREEN
# ==========================================

welcome_frame = tk.Frame(main, bg=BG)
welcome_frame.pack(expand=True, fill="both")

tk.Label(
    welcome_frame,
    text="V O L T  |  D R I V E",
    font=("Arial", 15, "bold"),
    fg=BLUE,
    bg=BG
).pack(pady=(100, 25))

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

# Date and time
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

tk.Frame(
    dashboard,
    bg="#263546",
    height=2
).pack(fill="x", padx=20)

# ==========================================
# FUEL AND WEATHER CONTAINER
# ==========================================

systems_frame = tk.Frame(
    dashboard,
    bg=BG
)
systems_frame.pack(
    expand=True,
    fill="both",
    padx=10,
    pady=10
)

systems_frame.grid_columnconfigure(0, weight=1)
systems_frame.grid_columnconfigure(1, weight=1)
systems_frame.grid_rowconfigure(0, weight=1)

# ==========================================
# LOAD FUEL SYSTEM
# ==========================================

fuel_system = FuelSystem(systems_frame)

fuel_system.frame.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=5
)

# ==========================================
# LOAD WEATHER SYSTEM
# ==========================================

weather_system = WeatherSystem(systems_frame)

weather_system.frame.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=5
)

# ==========================================
# START DRIVE
# ==========================================

def start_drive():

    welcome_frame.pack_forget()

    root.geometry("1200x760")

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

# Footer
tk.Label(
    welcome_frame,
    text="DRIVE SMART  •  DRIVE SAFE",
    font=("Arial", 9, "bold"),
    fg="#435366",
    bg=BG
).pack(side="bottom", pady=20)

# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()
