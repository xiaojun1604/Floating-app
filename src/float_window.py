import tkinter as tk
from tkinter import ttk, messagebox
import threading

from vpn_manager import get_vpn_list, get_vpn_status, toggle_vpn
from config import load_config, save_config, get_auto_start, set_auto_start


class FloatWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()

        self.cfg = load_config()
        self.auto_start_var = tk.BooleanVar(value=get_auto_start())
        self.selected_vpn = tk.StringVar(value=self.cfg.get("selected_vpn", ""))
        self.current_status = "disconnected"
        self.is_toggling = False

        self._setup_window()
        self._setup_ui()
        self._setup_bindings()
        self._restore_position()
        self._start_status_polling()

        self.root.deiconify()
        self.root.mainloop()

    def _setup_window(self):
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.95)

        width, height = 280, 110
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        pos = self.cfg.get("window_position")
        if pos:
            x, y = pos
        else:
            x = screen_w - width - 20
            y = screen_h - height - 60

        self.root.geometry(f"{width}x{height}+{x}+{y}")

        self.frame = tk.Frame(
            self.root,
            bg="#282828",
            borderwidth=0,
            highlightthickness=0
        )
        self.frame.pack(fill=tk.BOTH, expand=True)

        for i in range(3):
            self.frame.grid_columnconfigure(i, weight=1)
        self.frame.grid_rowconfigure(0, weight=1)
        self.frame.grid_rowconfigure(1, weight=1)

    def _setup_ui(self):
        vpn_frame = tk.Frame(self.frame, bg="#282828")
        vpn_frame.grid(row=0, column=0, columnspan=3, sticky="ew", padx=12, pady=(12, 6))

        tk.Label(vpn_frame, text="VPN:", bg="#282828", fg="white", font=("Arial", 10)).pack(side=tk.LEFT)

        self.vpn_combo = ttk.Combobox(
            vpn_frame,
            textvariable=self.selected_vpn,
            state="readonly",
            width=18,
            font=("Arial", 10)
        )
        self.vpn_combo.pack(side=tk.LEFT, padx=8)
        self._refresh_vpn_list()

        self.toggle_btn = tk.Button(
            vpn_frame,
            text="连接",
            command=self._on_toggle,
            width=6,
            bg="#4a4a4a",
            fg="white",
            relief=tk.FLAT,
            font=("Arial", 9)
        )
        self.toggle_btn.pack(side=tk.LEFT)

        status_frame = tk.Frame(self.frame, bg="#282828")
        status_frame.grid(row=1, column=0, columnspan=3, sticky="ew", padx=12, pady=(0, 12))

        tk.Label(status_frame, text="状态:", bg="#282828", fg="#888888", font=("Arial", 9)).pack(side=tk.LEFT)

        self.status_label = tk.Label(
            status_frame,
            text="已断开",
            bg="#282828",
            fg="#ff6b6b",
            font=("Arial", 9)
        )
        self.status_label.pack(side=tk.LEFT, padx=6)

        self.status_indicator = tk.Label(
            status_frame,
            text="●",
            bg="#282828",
            fg="#ff6b6b",
            font=("Arial", 10)
        )
        self.status_indicator.pack(side=tk.LEFT)

        self.root.config(menu=self._create_menu())

    def _create_menu(self):
        menu = tk.Menu(self.root, tearoff=0, bg="#333333", fg="white")

        menu.add_checkbutton(
            label="开机自启",
            variable=self.auto_start_var,
            command=self._on_auto_start_toggle
        )

        menu.add_separator()
        menu.add_command(label="刷新VPN列表", command=self._refresh_vpn_list)
        menu.add_separator()
        menu.add_command(label="关于", command=self._show_about)
        menu.add_separator()
        menu.add_command(label="退出", command=self._on_exit)

        return menu

    def _setup_bindings(self):
        self.frame.bind("<Button-1>", self._on_press)
        self.frame.bind("<B1-Motion>", self._on_drag)
        self.root.bind("<Button-3>", self._show_context_menu)

        self.selected_vpn.trace_add("write", self._on_vpn_select)

    def _restore_position(self):
        pos = self.cfg.get("window_position")
        if pos:
            self.root.geometry(f"+{pos[0]}+{pos[1]}")

    def _on_press(self, event):
        self._drag_start_x = event.x
        self._drag_start_y = event.y

    def _on_drag(self, event):
        x = self.root.winfo_x() + (event.x - self._drag_start_x)
        y = self.root.winfo_y() + (event.y - self._drag_start_y)
        self.root.geometry(f"+{x}+{y}")

    def _show_context_menu(self, event):
        menu = self._create_menu()
        menu.tk_popup(event.x_root, event.y_root)
        menu.destroy()

    def _on_vpn_select(self, *args):
        vpn = self.selected_vpn.get()
        self.cfg["selected_vpn"] = vpn
        save_config(self.cfg)
        self._update_status()

    def _on_toggle(self):
        if self.is_toggling:
            return

        vpn = self.selected_vpn.get()
        if not vpn:
            return

        self.is_toggling = True
        self.toggle_btn.config(state=tk.DISABLED, text="...")

        def do_toggle():
            success, msg = toggle_vpn(vpn)
            self.root.after(0, lambda: self._on_toggle_result(success, msg))

        threading.Thread(target=do_toggle, daemon=True).start()

    def _on_toggle_result(self, success, msg):
        self.is_toggling = False
        self.toggle_btn.config(state=tk.NORMAL)
        self._update_status()

    def _on_auto_start_toggle(self):
        enabled = self.auto_start_var.get()
        set_auto_start(enabled)
        self.cfg["auto_start"] = enabled
        save_config(self.cfg)

    def _refresh_vpn_list(self):
        vpns = get_vpn_list()
        self.vpn_combo["values"] = vpns
        if vpns and not self.selected_vpn.get():
            self.selected_vpn.set(vpns[0])

    def _update_status(self):
        vpn = self.selected_vpn.get()
        if not vpn:
            self.current_status = "disconnected"
        else:
            self.current_status = get_vpn_status(vpn)

        if self.current_status == "connected":
            self.status_label.config(text="已连接", fg="#51cf66")
            self.status_indicator.config(fg="#51cf66", text="●")
            self.toggle_btn.config(text="断开", bg="#c92a2a")
        else:
            self.status_label.config(text="已断开", fg="#ff6b6b")
            self.status_indicator.config(fg="#ff6b6b", text="●")
            self.toggle_btn.config(text="连接", bg="#4a4a4a")

    def _start_status_polling(self):
        def poll():
            self._update_status()
            self.root.after(2000, poll)

        self.root.after(2000, poll)

    def _save_position(self):
        geom = self.root.geometry()
        parts = geom.split("+")
        if len(parts) >= 3:
            x, y = int(parts[1]), int(parts[2])
            self.cfg["window_position"] = [x, y]
            save_config(self.cfg)

    def _show_about(self):
        messagebox.showinfo("关于", "VPN 悬浮管理工具 v1.0\n\n快速控制Windows VPN连接")

    def _on_exit(self):
        self._save_position()
        self.root.quit()
