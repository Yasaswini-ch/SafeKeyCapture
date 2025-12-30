import tkinter as tk
from datetime import datetime
import os

LOG_FILE = "captured_keys.txt"


class KeyCaptureApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Safe Key Capture (Consent Required)")
        self.root.geometry("420x300")

        self.capturing = False
        self.consent = tk.BooleanVar(value=False)

        # UI
        tk.Label(
            root,
            text="This app captures keys ONLY while this window is focused.",
            wraplength=380
        ).pack(pady=(10, 5))

        tk.Checkbutton(
            root,
            text="I consent to local-only key capture",
            variable=self.consent
        ).pack()

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        self.start_btn = tk.Button(
            btn_frame, text="Start Capture", command=self.start_capture
        )
        self.start_btn.pack(side=tk.LEFT, padx=6)

        self.stop_btn = tk.Button(
            btn_frame, text="Stop Capture", command=self.stop_capture, state=tk.DISABLED
        )
        self.stop_btn.pack(side=tk.LEFT, padx=6)

        self.status = tk.Label(root, text="Status: stopped")
        self.status.pack(pady=5)

        tk.Label(root, text="Recent keys (local only):").pack()
        self.log_view = tk.Text(root, height=8, state=tk.DISABLED)
        self.log_view.pack(fill=tk.BOTH, padx=8, pady=(4, 8), expand=True)

        root.protocol("WM_DELETE_WINDOW", self.on_close)

    # ---------------- Logic ---------------- #

    def _append_view(self, text):
        self.log_view.config(state=tk.NORMAL)
        self.log_view.insert(tk.END, text + "\n")
        self.log_view.see(tk.END)
        self.log_view.config(state=tk.DISABLED)

    def start_capture(self):
        if not self.consent.get():
            self.status.config(text="Status: consent required to start")
            return

        if self.capturing:
            return

        self.capturing = True
        self.root.bind_all("<Key>", self.on_key)
        self.root.focus_force()

        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.status.config(text=f"Status: capturing to {LOG_FILE}")
        self._append_view("--- Capture started ---")

    def stop_capture(self):
        if not self.capturing:
            return

        self.capturing = False
        self.root.unbind_all("<Key>")

        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status.config(text="Status: stopped")
        self._append_view("--- Capture stopped ---")

    def on_key(self, event):
        if not self.capturing or not self.consent.get():
            return

        key = event.keysym
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"{timestamp} - {key}"

        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")

        self._append_view(line)

    def on_close(self):
        if self.capturing:
            self.stop_capture()
        self.root.destroy()


# ---------------- Main ---------------- #

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    root = tk.Tk()
    app = KeyCaptureApp(root)
    root.mainloop()
