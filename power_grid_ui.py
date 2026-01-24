import customtkinter as ctk
import datetime
import random

#  THEME 
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class SmartGridApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # -- Window Setup ---
        self.title("Intelligent Power Grid Monitoring System")
        self.geometry("950x720")
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.configure(fg_color="#0b0f1a")  # dark blue background

        self.history = []

        # -------- Sidebar --------
        self.sidebar = ctk.CTkFrame(
            self, width=200, corner_radius=0, fg_color="#0f172a"
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        self.logo_label = ctk.CTkLabel(
            self.sidebar,
            text="GRID OS v1.0",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#60a5fa"
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(30, 20))

        self.scope_btn = ctk.CTkButton(
            self.sidebar,
            text="Future Scope",
            fg_color="#1e40af",
            hover_color="#2563eb",
            command=self.show_future_scope
        )
        self.scope_btn.grid(row=1, column=0, padx=20, pady=10)

        self.sim_switch = ctk.CTkSwitch(
            self.sidebar,
            text="Real-time Simulation",
            progress_color="#38bdf8"
        )
        self.sim_switch.grid(row=2, column=0, padx=20, pady=20)

        # -------- Main Area --------
        self.main_frame = ctk.CTkFrame(
            self, fg_color="#020617", corner_radius=20
        )
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=30, pady=25)

        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="⚡ Intelligent Power Grid Monitoring System",
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color="#e0f2fe"
        )
        self.title_label.pack(pady=(25, 35))

        # -------- Input Section --------
        self.input_container = ctk.CTkFrame(
            self.main_frame,
            fg_color="#020617",
            border_width=2,
            border_color="#1e3a8a",
            corner_radius=15
        )
        self.input_container.pack(fill="x", padx=30, pady=10)

        self.v_label = ctk.CTkLabel(
            self.input_container,
            text="Voltage Input (V)",
            text_color="#93c5fd"
        )
        self.v_label.grid(row=0, column=0, padx=25, pady=25)

        self.voltage_entry = ctk.CTkEntry(
            self.input_container,
            placeholder_text="e.g. 220",
            width=160,
            fg_color="#020617",
            border_color="#38bdf8"
        )
        self.voltage_entry.grid(row=0, column=1, padx=10)

        self.l_label = ctk.CTkLabel(
            self.input_container,
            text="Load Value (kW)",
            text_color="#93c5fd"
        )
        self.l_label.grid(row=0, column=2, padx=25, pady=25)

        self.load_entry = ctk.CTkEntry(
            self.input_container,
            placeholder_text="e.g. 5.5",
            width=160,
            fg_color="#020617",
            border_color="#38bdf8"
        )
        self.load_entry.grid(row=0, column=3, padx=10)

        # -------- Analyze Button --------
        self.analyze_btn = ctk.CTkButton(
            self.main_frame,
            text="ANALYZE GRID STATUS",
            height=55,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color="#2563eb",
            hover_color="#38bdf8",
            command=self.analyze_grid
        )
        self.analyze_btn.pack(fill="x", padx=40, pady=30)

        # -------- Status Box --------
        self.status_box = ctk.CTkFrame(
            self.main_frame,
            height=150,
            corner_radius=18,
            fg_color="#020617",
            border_width=2,
            border_color="#334155"
        )
        self.status_box.pack(fill="x", padx=40, pady=10)

        self.status_text = ctk.CTkLabel(
            self.status_box,
            text="SYSTEM STATUS : IDLE",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#60a5fa"
        )
        self.status_text.pack(expand=True, pady=40)

        # -------- Log --------
        self.log_label = ctk.CTkLabel(
            self.main_frame,
            text="Live Event Log",
            text_color="#94a3b8"
        )
        self.log_label.pack(anchor="w", padx=45, pady=(15, 0))

        self.log_box = ctk.CTkTextbox(
            self.main_frame,
            height=150,
            fg_color="#020617",
            text_color="#e5e7eb",
            border_color="#1e293b"
        )
        self.log_box.pack(fill="x", padx=40, pady=10)
        self.log_box.configure(state="disabled")

    # -------- Logic --------
    def analyze_grid(self):
        try:
            v = float(self.voltage_entry.get())
            l = float(self.load_entry.get())

            color = "#22c55e"
            msg = "SYSTEM STATUS : NORMAL"

            if v < 210:
                color = "#ef4444"
                msg = "FAULT : LOW VOLTAGE DETECTED"
            elif l > 8:
                color = "#facc15"
                msg = "WARNING : OVERLOAD CONDITION"

            self.status_text.configure(text=msg, text_color=color)
            self.status_box.configure(border_color=color)

            ts = datetime.datetime.now().strftime("%H:%M:%S")
            self.update_log(f"[{ts}] V={v}V | L={l}kW | {msg}\n")

        except ValueError:
            self.status_text.configure(
                text="ERROR : INVALID INPUT", text_color="#fb923c"
            )

    def update_log(self, entry):
        self.log_box.configure(state="normal")
        self.log_box.insert("0.0", entry)
        self.log_box.configure(state="disabled")

    def show_future_scope(self):
        scope = ctk.CTkToplevel(self)
        scope.title("Future Scope")
        scope.geometry("420x300")
        scope.configure(fg_color="#020617")

        txt = (
            "🚀 Future Scope\n\n"
            "• IoT Smart Meter Integration\n"
            "• AI-based Load Prediction\n"
            "• Renewable Energy Management\n"
            "• Cloud & Mobile Alerts"
        )

        lbl = ctk.CTkLabel(
            scope, text=txt, justify="left",
            font=ctk.CTkFont(size=14),
            text_color="#e0f2fe"
        )
        lbl.pack(pady=40, padx=25)

if __name__ == "__main__":
    app = SmartGridApp()
    app.mainloop()