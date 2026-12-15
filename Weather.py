
import tkinter as tk
import random
from datetime import datetime

# ==========================================
# VEHICLE WEATHER SYSTEM
# ==========================================

BG = "#080D14"
PANEL = "#111B28"
TEAL = "#00D6C9"
WHITE = "#F2F6FA"
GRAY = "#8293A5"
DARK_GRAY = "#263546"

class WeatherSystem:

    def __init__(self, parent):

        self.frame = tk.Frame(parent, bg=BG)

        # Weather options
        self.weather_options = [
            {
                "condition": "Sunny",
                "icon": "☀",
                "temp_range": (65, 85),
                "rain": (0, 10),
                "snow": (0, 0)
            },
            {
                "condition": "Partly Cloudy",
                "icon": "⛅",
                "temp_range": (55, 78),
                "rain": (5, 25),
                "snow": (0, 0)
            },
            {
                "condition": "Cloudy",
                "icon": "☁",
                "temp_range": (45, 65),
                "rain": (10, 35),
                "snow": (0, 5)
            },
            {
                "condition": "Rainy",
                "icon": "🌧",
                "temp_range": (40, 65),
                "rain": (65, 95),
                "snow": (0, 0)
            },
            {
                "condition": "Snowy",
                "icon": "❄",
                "temp_range": (15, 34),
                "rain": (0, 5),
                "snow": (60, 95)
            }
        ]

        # Header
        header = tk.Frame(self.frame, bg=BG)
        header.pack(fill="x", padx=20, pady=(15, 10))

        tk.Label(
            header,
            text="VEHICLE WEATHER",
            font=("Arial", 18, "bold"),
            fg=WHITE,
            bg=BG
        ).pack(side="left")

        tk.Label(
            header,
            text="LIVE SIMULATION",
            font=("Arial", 8, "bold"),
            fg=TEAL,
            bg=BG
        ).pack(side="right")

        tk.Frame(
            self.frame,
            bg=DARK_GRAY,
            height=2
        ).pack(fill="x", padx=20, pady=5)

        # Main panel
        main = tk.Frame(self.frame, bg=PANEL)
        main.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

        tk.Label(
            main,
            text="CURRENT CONDITIONS",
            font=("Arial", 10, "bold"),
            fg=GRAY,
            bg=PANEL
        ).pack(pady=(15, 4))

        self.date_label = tk.Label(
            main,
            text=datetime.now().strftime("%A, %B %d"),
            font=("Arial", 10),
            fg=GRAY,
            bg=PANEL
        )
        self.date_label.pack()

        # Weather icon
        self.icon_label = tk.Label(
            main,
            text="☀",
            font=("Arial", 48),
            fg=TEAL,
            bg=PANEL
        )
        self.icon_label.pack(pady=(5, 0))

        # Condition
        self.condition_label = tk.Label(
            main,
            text="Sunny",
            font=("Arial", 18, "bold"),
            fg=WHITE,
            bg=PANEL
        )
        self.condition_label.pack()

        # Temperature
        self.temp_label = tk.Label(
            main,
            text="72°F",
            font=("Arial", 42, "bold"),
            fg=TEAL,
            bg=PANEL
        )
        self.temp_label.pack(pady=(5, 0))

        self.feels_label = tk.Label(
            main,
            text="Feels like 70°F",
            font=("Arial", 12),
            fg=GRAY,
            bg=PANEL
        )
        self.feels_label.pack(pady=(0, 15))

        # Weather details
        details = tk.Frame(main, bg=PANEL)
        details.pack(fill="x", padx=10, pady=5)

        self.rain_value = self.create_detail(
            details, "RAIN PROBABILITY", "10%"
        )

        self.snow_value = self.create_detail(
            details, "SNOW PROBABILITY", "0%"
        )

        # Refresh button
        self.refresh_button = tk.Button(
            self.frame,
            text="REFRESH WEATHER",
            font=("Arial", 10, "bold"),
            fg=BG,
            bg=TEAL,
            activebackground="#00B8AD",
            activeforeground=BG,
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10,
            command=self.update_weather
        )
        self.refresh_button.pack(pady=12)

        self.update_weather()

    # ======================================
    # CREATE WEATHER DETAIL
    # ======================================

    def create_detail(self, parent, title, value):

        card = tk.Frame(
            parent,
            bg=BG,
            padx=5,
            pady=10
        )
        card.pack(
            side="left",
            expand=True,
            fill="both",
            padx=4
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 8, "bold"),
            fg=GRAY,
            bg=BG
        ).pack()

        label = tk.Label(
            card,
            text=value,
            font=("Arial", 17, "bold"),
            fg=TEAL,
            bg=BG
        )
        label.pack(pady=(5, 0))

        return label

    # ======================================
    # UPDATE WEATHER
    # ======================================

    def update_weather(self):

        weather = random.choice(self.weather_options)

        temperature = random.randint(
            *weather["temp_range"]
        )

        feels_like = temperature + random.randint(-6, 4)

        rain = random.randint(*weather["rain"])
        snow = random.randint(*weather["snow"])

        self.icon_label.config(text=weather["icon"])

        self.condition_label.config(
            text=weather["condition"]
        )

        self.temp_label.config(
            text=f"{temperature}°F"
        )

        self.feels_label.config(
            text=f"Feels like {feels_like}°F"
        )

        self.rain_value.config(text=f"{rain}%")
        self.snow_value.config(text=f"{snow}%")

        self.date_label.config(
            text=datetime.now().strftime("%A, %B %d")
        )
