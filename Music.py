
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

class MusicSystem:

    def __init__(self, parent):

        self.current_station = 0
        self.playing = True

        # Radio stations
        self.stations = [
            {"name": "VOLT FM", "frequency": "88.5", "genre": "Electronic"},
            {"name": "ROCK ZONE", "frequency": "92.1", "genre": "Rock"},
            {"name": "HIT MIX", "frequency": "96.7", "genre": "Pop"},
            {"name": "COUNTRY ROAD", "frequency": "101.3", "genre": "Country"},
            {"name": "HIP HOP CENTRAL", "frequency": "105.5", "genre": "Hip Hop"},
            {"name": "CHILL WAVE", "frequency": "107.9", "genre": "Lo-Fi"},
        ]

        # Main frame
        self.frame = tk.Frame(parent, bg=BG)

        # Main container
        container = tk.Frame(self.frame, bg=BG)
        container.pack(fill="both", expand=True, padx=25, pady=12)

        # Header
        header = tk.Frame(container, bg=BG)
        header.pack(fill="x", pady=(0, 10))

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

        # Radio panel
        main = tk.Frame(container, bg=PANEL)
        main.pack(fill="both", expand=True)

        # Station display
        tk.Label(
            main,
            text="NOW TUNED TO",
            font=("Arial", 11, "bold"),
            fg=GRAY,
            bg=PANEL
        ).pack(pady=(15, 3))

        self.frequency_label = tk.Label(
            main,
            text="88.5",
            font=("Arial", 55, "bold"),
            fg=CYAN,
            bg=PANEL
        )
        self.frequency_label.pack()

        tk.Label(
            main,
            text="FM",
            font=("Arial", 13, "bold"),
            fg=BLUE,
            bg=PANEL
        ).pack()

        self.station_label = tk.Label(
            main,
            text="VOLT FM",
            font=("Arial", 20, "bold"),
            fg=WHITE,
            bg=PANEL
        )
        self.station_label.pack(pady=(7, 2))

        self.genre_label = tk.Label(
            main,
            text="Electronic",
            font=("Arial", 11),
            fg=GRAY,
            bg=PANEL
        )
        self.genre_label.pack()

        # Playing status
        self.status_label = tk.Label(
            main,
            text="▶  RADIO PLAYING",
            font=("Arial", 10, "bold"),
            fg=CYAN,
            bg=PANEL
        )
        self.status_label.pack(pady=12)

        # Radio controls
        controls = tk.Frame(main, bg=PANEL)
        controls.pack(pady=5)

        self.play_button = self.button_style(
            controls, "Ⅱ", self.toggle_play, 5
        )
        self.button_style(
            controls, "⏮",
            lambda: self.change_station(-1), 5
        ).pack(side="left", padx=8)

        self.play_button.pack(side="left", padx=8)

        self.button_style(
            controls, "⏭",
            lambda: self.change_station(1), 5
        ).pack(side="left", padx=8)

        # Volume
        volume_frame = tk.Frame(main, bg=PANEL)
        volume_frame.pack(pady=10)

        tk.Label(
            volume_frame,
            text="VOLUME",
            font=("Arial", 10, "bold"),
            fg=GRAY,
            bg=PANEL
        ).pack()

        self.volume_value = tk.IntVar(value=50)

        volume_slider = tk.Scale(
            volume_frame,
            from_=0,
            to=100,
            orient="horizontal",
            variable=self.volume_value,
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

        # Station selection
        tk.Label(
            main,
            text="AVAILABLE STATIONS",
            font=("Arial", 11, "bold"),
            fg=GRAY,
            bg=PANEL
        ).pack(pady=(10, 7))

        station_list = tk.Frame(main, bg=PANEL)
        station_list.pack(pady=(0, 12))

        for i, station in enumerate(self.stations):

            row = i // 3
            col = i % 3

            tk.Button(
                station_list,
                text=station["name"],
                command=lambda index=i: self.select_station(index),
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

        # Footer
        tk.Label(
            container,
            text="VOLT DRIVE  •  ENTERTAINMENT SYSTEM",
            font=("Arial", 9),
            fg=GRAY,
            bg=BG
        ).pack(pady=8)

        self.update_station()

    # ======================================
    # BUTTON STYLE
    # ======================================

    def button_style(self, parent, text, command, width=7):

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

    # ======================================
    # UPDATE STATION
    # ======================================

    def update_station(self):

        station = self.stations[self.current_station]

        self.frequency_label.config(
            text=station["frequency"]
        )

        self.station_label.config(
            text=station["name"]
        )

        self.genre_label.config(
            text=station["genre"]
        )

        if self.playing:

            self.status_label.config(
                text="▶  RADIO PLAYING",
                fg=CYAN
            )

            self.play_button.config(text="Ⅱ")

        else:

            self.status_label.config(
                text="Ⅱ  RADIO PAUSED",
                fg=GRAY
            )

            self.play_button.config(text="▶")

    # ======================================
    # CHANGE STATION
    # ======================================

    def change_station(self, direction):

        self.current_station = (
            self.current_station + direction
        ) % len(self.stations)

        self.update_station()

    # ======================================
    # PLAY / PAUSE
    # ======================================

    def toggle_play(self):

        self.playing = not self.playing

        self.update_station()

    # ======================================
    # SELECT STATION
    # ======================================

    def select_station(self, index):

        self.current_station = index

        self.update_station()
