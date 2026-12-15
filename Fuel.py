
import tkinter as tk

# ==========================================
# VEHICLE FUEL SYSTEM
# ==========================================

TANK_SIZE = 15
MPG = 28

BG = "#080F18"
PANEL = "#101D2A"
CYAN = "#00D9B5"
WHITE = "#F0F7FF"
GREY = "#718397"
DARK = "#243747"
RED = "#FF4545"

class FuelSystem:

    def __init__(self, parent):

        self.fuel = 75

        # Main frame
        self.frame = tk.Frame(parent, bg=BG)

        # Header
        tk.Label(
            self.frame,
            text="VEHICLE STATUS",
            font=("Segoe UI", 11, "bold"),
            fg=CYAN,
            bg=BG
        ).pack(pady=(15, 5))

        tk.Label(
            self.frame,
            text="FUEL LEVEL",
            font=("Segoe UI", 23, "bold"),
            fg=WHITE,
            bg=BG
        ).pack()

        # Gauge
        self.canvas = tk.Canvas(
            self.frame,
            width=500,
            height=245,
            bg=BG,
            highlightthickness=0
        )
        self.canvas.pack(pady=5)

        # Information panel
        info = tk.Frame(self.frame, bg=PANEL)
        info.pack(fill="x", padx=20, pady=10)

        self.miles_label = tk.Label(
            info,
            text="315",
            font=("Segoe UI", 32, "bold"),
            fg=CYAN,
            bg=PANEL
        )
        self.miles_label.grid(
            row=0, column=0, pady=(15, 0), padx=20
        )

        tk.Label(
            info,
            text="MILES TO EMPTY",
            font=("Segoe UI", 9, "bold"),
            fg=GREY,
            bg=PANEL
        ).grid(row=1, column=0, pady=(0, 15))

        self.gallons_label = tk.Label(
            info,
            text="11.25 GAL",
            font=("Segoe UI", 20, "bold"),
            fg=WHITE,
            bg=PANEL
        )
        self.gallons_label.grid(
            row=0, column=1, pady=(15, 0), padx=15
        )

        tk.Label(
            info,
            text="FUEL IN TANK",
            font=("Segoe UI", 9, "bold"),
            fg=GREY,
            bg=PANEL
        ).grid(row=1, column=1, pady=(0, 15))

        # Fuel adjustment
        tk.Label(
            self.frame,
            text="FUEL LEVEL ADJUSTMENT",
            font=("Segoe UI", 9, "bold"),
            fg=GREY,
            bg=BG
        ).pack(pady=(10, 0))

        self.slider = tk.Scale(
            self.frame,
            from_=0,
            to=100,
            orient="horizontal",
            command=self.update_fuel,
            bg=BG,
            fg=WHITE,
            troughcolor=DARK,
            activebackground=CYAN,
            highlightthickness=0,
            showvalue=False,
            length=420
        )
        self.slider.set(self.fuel)
        self.slider.pack(pady=5)

        # Footer
        tk.Label(
            self.frame,
            text="FUEL SYSTEM | ONLINE",
            font=("Segoe UI", 8, "bold"),
            fg=CYAN,
            bg=BG
        ).pack(pady=10)

        self.update_fuel(self.fuel)

    # ======================================
    # DRAW FUEL GAUGE
    # ======================================

    def draw_gauge(self, value):

        self.canvas.delete("all")

        x1, y1 = 90, 15
        x2, y2 = 410, 335

        value = max(0, min(100, value))

        # Background semicircle
        self.canvas.create_arc(
            x1, y1, x2, y2,
            start=0,
            extent=180,
            style=tk.ARC,
            outline=DARK,
            width=24
        )

        # Fuel fill
        if value > 0:
            self.canvas.create_arc(
                x1, y1, x2, y2,
                start=180,
                extent=-180 * (value / 100),
                style=tk.ARC,
                outline=CYAN,
                width=24
            )

        # Percentage
        self.canvas.create_text(
            250, 145,
            text=f"{int(value)}%",
            font=("Segoe UI", 46, "bold"),
            fill=WHITE
        )

        self.canvas.create_text(
            250, 185,
            text="FUEL REMAINING",
            font=("Segoe UI", 10, "bold"),
            fill=GREY
        )

        self.canvas.create_text(
            85, 205,
            text="E",
            font=("Segoe UI", 16, "bold"),
            fill=GREY
        )

        self.canvas.create_text(
            415, 205,
            text="F",
            font=("Segoe UI", 16, "bold"),
            fill=GREY
        )

    # ======================================
    # UPDATE FUEL
    # ======================================

    def update_fuel(self, value):

        self.fuel = float(value)

        gallons = TANK_SIZE * self.fuel / 100
        miles = gallons * MPG

        self.draw_gauge(self.fuel)

        self.miles_label.config(text=str(int(miles)))
        self.gallons_label.config(text=f"{gallons:.2f} GAL")

        if self.fuel <= 15:
            self.miles_label.config(fg=RED)
        else:
            self.miles_label.config(fg=CYAN)
