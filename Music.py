
import tkinter as tk

# ==========================================
# VOLT DRIVE - MUSIC BRANCH
# ==========================================

BG = "#080D14"
PANEL = "#101D2A"
BLUE = "#00CFFF"
CYAN = "#00D9B5"
WHITE = "#FFFFFF"
GRAY = "#8295A8"

# ==========================================
# RADIO STATIONS
# ==========================================

stations = [
    {"name": "VOLT FM", "frequency": "88.5", "genre": "Electronic"},
    {"name": "ROCK ZONE", "frequency": "92.1", "genre": "Rock"},
    {"name": "HIT MIX", "frequency": "96.7", "genre": "Pop"},
    {"name": "COUNTRY ROAD", "frequency": "101.3", "genre": "Country"},
    {"name": "HIP HOP CENTRAL", "frequency": "105.5", "genre": "Hip Hop"},
    {"name": "CHILL WAVE", "frequency": "107.9", "genre": "Lo-Fi"},
]

current_station = 0
playing = True

# ==========================================
# WINDOW
# ==========================================

root = tk.Tk()
root.title("VOLT Drive - Music")
root.configure(bg=BG)

root.resizable(True, True)
root.minsize(700, 550)

# Start at a size that fits the entire interface
root.geometry("950x680")
# ==========================================
# MAIN CONTAINER
# ==========================================

container = tk.Frame(root, bg=BG)
container.pack(fill="both", expand=True, padx=25, pady=12)

# Allow resizing
container.grid_rowconfigure(1, weight=1)
container.grid_columnconfigure(0, weight=1)

# ==========================================
# HEADER
# ==========================================

header = tk.Frame(container, bg=BG)
header.grid(row=0, column=0, sticky="ew", pady=(0, 10))

tk.Label(
    header,
    text="VOLT DRIVE",
    font=("Arial", 23, "bold"),
    fg=CYAN,
    bg=BG
).pack(side="left")

tk.Label(
    header,
    text="MUSIC SYSTEM",
    font=("Arial", 12, "bold"),
    fg=GRAY,
    bg=BG
).pack(side="right")

# ==========================================
# MAIN RADIO PANEL
# ==========================================

main = tk.Frame(container, bg=PANEL)
main.grid(row=1, column=0, sticky="nsew")

# Center content vertically
main.grid_columnconfigure(0, weight=1)

# ==========================================
# STATION DISPLAY
# ==========================================

tk.Label(
    main,
    text="NOW TUNED TO",
    font=("Arial", 11, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(pady=(15, 3))

frequency_label = tk.Label(
    main,
    text="88.5",
    font=("Arial", 55, "bold"),
    fg=CYAN,
    bg=PANEL
)
frequency_label.pack()

tk.Label(
    main,
    text="FM",
    font=("Arial", 13, "bold"),
    fg=BLUE,
    bg=PANEL
).pack()

station_label = tk.Label(
    main,
    text="VOLT FM",
    font=("Arial", 20, "bold"),
    fg=WHITE,
    bg=PANEL
)
station_label.pack(pady=(7, 2))

genre_label = tk.Label(
    main,
    text="Electronic",
    font=("Arial", 11),
    fg=GRAY,
    bg=PANEL
)
genre_label.pack()

# ==========================================
# PLAYING STATUS
# ==========================================

status_label = tk.Label(
    main,
    text="▶  RADIO PLAYING",
    font=("Arial", 10, "bold"),
    fg=CYAN,
    bg=PANEL
)
status_label.pack(pady=12)

# ==========================================
# RADIO CONTROLS
# ==========================================

controls = tk.Frame(main, bg=PANEL)
controls.pack(pady=5)

def button_style(parent, text, command, width=7):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 14, "bold"),
        fg=WHITE,
        bg="#183044",
        activebackground=CYAN,
        activeforeground=BG,
        relief="flat",
        width=width,
        cursor="hand2",
        pady=7
    )

def update_station():
    station = stations[current_station]

    frequency_label.config(text=station["frequency"])
    station_label.config(text=station["name"])
    genre_label.config(text=station["genre"])

    if playing:
        status_label.config(
            text="▶  RADIO PLAYING",
            fg=CYAN
        )
        play_button.config(text="Ⅱ")
    else:
        status_label.config(
            text="Ⅱ  RADIO PAUSED",
            fg=GRAY
        )
        play_button.config(text="▶")

def change_station(direction):
    global current_station

    current_station = (
        current_station + direction
    ) % len(stations)

    update_station()

def toggle_play():
    global playing

    playing = not playing
    update_station()

button_style(
    controls,
    "⏮",
    lambda: change_station(-1),
    5
).pack(side="left", padx=8)

play_button = button_style(
    controls,
    "Ⅱ",
    toggle_play,
    5
)
play_button.pack(side="left", padx=8)

button_style(
    controls,
    "⏭",
    lambda: change_station(1),
    5
).pack(side="left", padx=8)

# ==========================================
# VOLUME
# ==========================================

volume_frame = tk.Frame(main, bg=PANEL)
volume_frame.pack(pady=10)

tk.Label(
    volume_frame,
    text="VOLUME",
    font=("Arial", 10, "bold"),
    fg=GRAY,
    bg=PANEL
).pack()

volume_value = tk.IntVar(value=50)

volume_slider = tk.Scale(
    volume_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=volume_value,
    bg=PANEL,
    fg=CYAN,
    troughcolor="#263C50",
    highlightthickness=0,
    activebackground=CYAN,
    length=280,
    font=("Arial", 9),
    showvalue=True
)
volume_slider.pack()

# ==========================================
# STATION SELECTION
# ==========================================

tk.Label(
    main,
    text="AVAILABLE STATIONS",
    font=("Arial", 11, "bold"),
    fg=GRAY,
    bg=PANEL
).pack(pady=(10, 7))

station_list = tk.Frame(main, bg=PANEL)
station_list.pack(pady=(0, 12))

for i, station in enumerate(stations):

    def select_station(index=i):
        global current_station
        current_station = index
        update_station()

    row = i // 3
    col = i % 3

    tk.Button(
        station_list,
        text=station["name"],
        command=select_station,
        font=("Arial", 9, "bold"),
        fg=CYAN,
        bg="#183044",
        activebackground=CYAN,
        activeforeground=BG,
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=7
    ).grid(
        row=row,
        column=col,
        padx=4,
        pady=4,
        sticky="ew"
    )

# ==========================================
# FOOTER
# ==========================================

footer = tk.Frame(container, bg=BG)
footer.grid(row=2, column=0, sticky="ew", pady=(8, 0))

tk.Label(
    footer,
    text="VOLT DRIVE  •  ENTERTAINMENT SYSTEM",
    font=("Arial", 9),
    fg=GRAY,
    bg=BG
).pack()

# ==========================================
# START
# ==========================================

# Automatically adjust window to fit all widgets
root.update_idletasks()

window_width = root.winfo_reqwidth()
window_height = root.winfo_reqheight()

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

window_width = min(window_width, screen_width - 80)
window_height = min(window_height, screen_height - 100)

x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2

root.geometry(
    f"{window_width}x{window_height}+{x}+{y}"
)

root.mainloop()
