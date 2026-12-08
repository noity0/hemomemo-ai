# -*- coding: utf-8 -*-
r"""
☪ HEMOMEMO AI — DESKTOP APP v2.1 (Ultra-People Package)
=====================================================================
Poora LOCAL desktop app: chat + coding + API server + ultra video gen.

Chalein (source):
  py -3 desktop_app\hemomemo_desktop.py

Chalein (EXE):
  Hemomemo-Ultra-Brain.exe            → poori app + API + linking
  Hemomemo-Ultra-Brain.exe --silent-link → sirf background link (no window)

Features:
  • 💬 Chat — apna local NumPy dimagh (koi AI API nahi)
  • 🎬 Video — text se ultra-realistic video (max 5 min, MP4 + voice)
  • 🎬 Modify — maujooda video ko naye prompt se badlein
  • 🔗 Linking — Local Digital Brain auto-connect (100% local, no UNC)
  • 🌐 API — local API server (127.0.0.1:8790) sirf Server ON button se
  • ☪ QANOON — compliance page (100% local, hidden, no cloud)

QANOON: 100% local, server OFF by default, no AI platform API, no cloud.
"""

import os
import sys
import json
import re
import queue
import shutil
import threading
import traceback
import datetime
import subprocess
import time
from typing import Optional, Callable, Dict, Any, List

# ── ROOT-TALASH (EXE-safe) ───────────────────────────────────────────
# Onefile EXE me __file__ _MEIPASS me hoti hai. Persistent cheezein
# (output, config, logs, bin/ffmpeg) EXE ke folder me honi chahiye.
FROZEN = bool(getattr(sys, "frozen", False))
if FROZEN:
    ROOT = os.path.dirname(os.path.abspath(sys.executable))
    APP_DIR = ROOT
    MEIPASS = getattr(sys, "_MEIPASS", ROOT)
else:
    APP_DIR = os.path.dirname(os.path.abspath(__file__))
    ROOT = os.path.dirname(APP_DIR)        # D:\HemomemoUltra-People
    MEIPASS = ROOT
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
if MEIPASS not in sys.path:
    sys.path.insert(0, MEIPASS)

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog

# ── Hemomemo modules (live import) ───────────────────────────────────
from video.text_to_video_ai import TextToVideoAI
from video.ultra_video_engine import UltraVideoEngine
from audio.ai_voice import AIVoiceGenerator
from linking.connection_system import (
    ConnectionHub, get_hub, quick_link, quick_status, quick_autoreconnect,
)

# Ownership / anti-rebrand layer (100% local, no network)
try:
    from security import ownership as owner_guard
except Exception:
    owner_guard = None

# Local Digital Brain linking (100% local, no external computers)
try:
    from linking_system import (
        get_digital_brain_status, get_digital_brain_categories,
        get_digital_brain_content, search_digital_brain)
except ImportError:
    # Fallback if linking_system not available
    pass

# ── Beautiful Theme (Enhanced Muslim emerald + gold, WhatsApp-style) ─────
C_BG      = "#ece5dd"      # Background cream
C_PANEL   = "#ffffff"      # White panel
C_CARD    = "#ffffff"      # White card
C_CARD2   = "#f8f9fa"      # Light card background
C_BORDER  = "#d1d7db"      # Border gray
C_ACCENT  = "#25d366"      # WhatsApp green
C_ACCENT_DARK = "#128c7e"  # Dark green
C_ACCENT_LIGHT = "#dcf8c6" # Light green
C_GOLD    = "#f39c12"      # Gold accent
C_GOLD_DARK = "#d68910"    # Dark gold
C_TEXT    = "#2c3e50"      # Dark text
C_DIM     = "#7f8c8d"      # Dim text
C_USERBG  = "#d9fdd3"      # User message background
C_AIBG    = "#e8f5e9"      # AI message background
C_DANGER  = "#e74c3c"      # Danger red
C_WAHEAD  = "#075e54"      # WhatsApp header
C_VIDEO   = "#8e44ad"      # Video section purple
C_SUCCESS = "#27ae60"      # Success green
C_INFO    = "#3498db"      # Info blue
C_WARNING = "#f39c12"     # Warning orange

# Chat specific colors
C_CHAT_BG      = "#f0f2f5"      # Chat background
C_CHAT_INPUT   = "#ffffff"      # Chat input background
C_CHAT_INPUT_FOCUS = "#f8f9fa" # Chat input focus background
C_CHAT_USER    = "#d9fdd3"      # User message color
C_CHAT_AI      = "#e8f5e9"      # AI message color

F_FONT    = ("Segoe UI", 11)
F_SMALL   = ("Segoe UI", 9)
F_BOLD    = ("Segoe UI", 11, "bold")
F_H1      = ("Segoe UI", 17, "bold")
F_H2      = ("Segoe UI", 13, "bold")
F_H3      = ("Segoe UI", 11, "bold")
F_MONO    = ("Consolas", 9)
F_CHAT    = ("Segoe UI", 10)   # Chat font

MODEL_NAME = "Hemomemo AI"

MODEL_NAME = "Hemomemo AI"
APP_VERSION = "5.2.0 Ultra-People"

# ── QANOON: Video generation enabled (user-hukum) ───────────────────
VIDEO_GENERATION = True

# ── Global state ─────────────────────────────────────────────────────
_LOCK = threading.Lock()
_STATE = {"prewarmed": False, "reload_n": 0}
_app_instance = None


# ═════════════════════════════════════════════════════════════════════
# UTILITY FUNCTIONS
# ═════════════════════════════════════════════════════════════════════

def _log(msg: str):
    try:
        with open(os.path.join(APP_DIR, "_app_log.txt"), "a",
                  encoding="utf-8", errors="replace") as f:
            f.write("[%s] %s\n" % (datetime.datetime.now().strftime("%H:%M:%S"), msg))
    except Exception:
        pass


def _resource(*parts) -> str:
    """Bundled resource (icon etc.) — _MEIPASS ya EXE folder."""
    p1 = os.path.join(MEIPASS, *parts)
    if os.path.exists(p1):
        return p1
    return os.path.join(ROOT, *parts)


def _open_path(path: str):
    """Explorer / default player me kholo (no console window)."""
    try:
        if not path or not os.path.exists(path):
            return False
        if os.name == "nt":
            os.startfile(path)  # type: ignore[attr-defined]
        else:
            subprocess.Popen(["xdg-open", path])
        return True
    except Exception:
        return False


def _imp(pkg: str, mod: str):
    return __import__("%s.%s" % (pkg, mod), fromlist=[mod])


# ═════════════════════════════════════════════════════════════════════
# SCROLLABLE PAGE (scrollbar + mouse wheel + touch/one-finger drag)
# ═════════════════════════════════════════════════════════════════════

class ScrollableFrame(tk.Frame):
    """Vertical scroll page: always-visible scrollbar, wheel and touch drag.

    Content is packed into ``.inner``. The scrollbar stays visible even when
    the page fits, so every section has the same, predictable scroll control.
    """

    def __init__(self, master, bg=C_BG, **kwargs):
        super().__init__(master, bg=bg, **kwargs)
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0, bd=0)
        self.vsb = ttk.Scrollbar(self, orient="vertical",
                                 command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vsb.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.vsb.pack(side="right", fill="y")

        self.inner = tk.Frame(self.canvas, bg=bg)
        self._win = self.canvas.create_window(
            (0, 0), window=self.inner, anchor="nw")
        self.inner.bind("<Configure>", self._on_inner)
        self.canvas.bind("<Configure>", self._on_canvas)
        self._drag_y = 0

        # Wheel over the page background and every non-text child.
        self.canvas.bind("<MouseWheel>", self._on_wheel)
        self.inner.bind("<MouseWheel>", self._on_wheel)
        # Touch / one-finger drag on empty areas.
        self.canvas.bind("<ButtonPress-1>", self._on_press)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)

    def _on_inner(self, _event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas(self, event):
        self.canvas.itemconfigure(self._win, width=event.width)

    def _on_wheel(self, event):
        delta = getattr(event, "delta", 0)
        if delta:
            steps = int(-delta / 120) or (-1 if delta > 0 else 1)
            self.canvas.yview_scroll(steps * 3, "units")
        return "break"

    def _canvas_xy(self, event):
        return (event.x_root - self.canvas.winfo_rootx(),
                event.y_root - self.canvas.winfo_rooty())

    def _on_press(self, event):
        x, y = self._canvas_xy(event)
        self._drag_y = y
        self.canvas.scan_mark(x, y)

    def _on_drag(self, event):
        x, y = self._canvas_xy(event)
        self.canvas.scan_dragto(x, y, gain=1)

    def _on_release(self, _event=None):
        self._drag_y = 0

    def enable_scroll_children(self):
        """Bind wheel + touch drag on labels/frames (skip text/inputs)."""
        self._bind_children(self.inner)

    def _bind_children(self, widget):
        for child in widget.winfo_children():
            if isinstance(child, (tk.Text, tk.Entry, tk.Scale,
                                  ttk.Scrollbar, ttk.Combobox)):
                continue
            child.bind("<MouseWheel>", self._on_wheel, add="+")
            child.bind("<ButtonPress-1>", self._on_press, add="+")
            child.bind("<B1-Motion>", self._on_drag, add="+")
            child.bind("<ButtonRelease-1>", self._on_release, add="+")
            self._bind_children(child)


# ═════════════════════════════════════════════════════════════════════
# SOCH-BUBBLE (asli animation + REAL chat_once stages)
# ═════════════════════════════════════════════════════════════════════

class ThinkingBubble:
    """Animated thinking bubble driven by chat_once(progress=...) stages.

    Har stage asli pipeline se aata hai (samajh → yaad → soch → research →
    verify → seekh). Koi canned/fake stage nahi. Animation Tk main thread
    par chalti hai; worker thread sirf queue me stage daalta hai.
    """

    SPIN = ("⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏")

    def __init__(self, app, parent):
        self.app = app
        self._q = queue.Queue()
        self._alive = True
        self._i = 0
        self._seen = 0
        self._after = None

        self.bubble = tk.Frame(parent, bg=C_BG)
        self.bubble.pack(fill="x", padx=10, pady=5)
        self.label = tk.Label(
            self.bubble, text="AI: ⠋ Soch raha hoon…", font=F_FONT,
            bg=C_AIBG, fg=C_TEXT, wraplength=760, justify="left",
            padx=12, pady=8, anchor="w")
        self.label.pack(fill="x")
        self.label._bubble = self.bubble
        self.stage_var = tk.StringVar(value="🧠 dimagh jaag raha hai…")
        self.stage_lbl = tk.Label(
            self.bubble, textvariable=self.stage_var, font=F_SMALL,
            bg=C_AIBG, fg=C_DIM, wraplength=740, justify="left",
            padx=14, pady=2, anchor="w")
        self.stage_lbl.pack(fill="x", pady=(0, 4))
        self.bar = ttk.Progressbar(self.bubble, mode="indeterminate")
        self.bar.pack(fill="x", padx=14, pady=(0, 8))
        try:
            self.bar.start(12)
        except Exception:
            pass
        try:
            app.chat_canvas.yview_moveto(1.0)
        except Exception:
            pass
        self._tick()

    # worker thread se safe: sirf queue-put
    def push(self, stage):
        try:
            if stage:
                self._q.put(str(stage))
        except Exception:
            pass

    def _tick(self):
        if not self._alive:
            return
        changed = False
        while True:
            try:
                stage = self._q.get_nowait()
            except queue.Empty:
                break
            self._seen += 1
            self.stage_var.set(stage)
            changed = True
        self._i = (self._i + 1) % len(self.SPIN)
        dots = "." * (1 + (self._i % 3))
        try:
            self.label.configure(
                text="AI: %s Soch raha hoon%s" % (self.SPIN[self._i], dots))
        except Exception:
            return
        if changed:
            try:
                self.app.chat_canvas.yview_moveto(1.0)
            except Exception:
                pass
        self._after = self.app.after(140, self._tick)

    def stop(self):
        self._alive = False
        if self._after is not None:
            try:
                self.app.after_cancel(self._after)
            except Exception:
                pass
            self._after = None
        try:
            self.bar.stop()
        except Exception:
            pass
        try:
            if self.bubble.winfo_exists():
                self.bubble.destroy()
        except Exception:
            pass


# ═════════════════════════════════════════════════════════════════════
# MAIN APP CLASS
# ═════════════════════════════════════════════════════════════════════

class HemomemoDesktopApp(tk.Tk):
    """Hemomemo AI Desktop — chat + video + linking + API server."""

    def __init__(self):
        # DPI awareness for proper screenshots
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            pass
            
        super().__init__()
        self.title(f"🎬 Hemomemo AI - Ultra Desktop v{APP_VERSION} | by HMHS")
        self.geometry("1240x830")
        self.minsize(1040, 700)
        self.configure(bg=C_BG)
        self._set_window_icon()

        # App state
        self.video_engine = UltraVideoEngine()
        self.ai = TextToVideoAI()
        self.voice_gen = AIVoiceGenerator()
        self.connection = get_hub()

        self.is_generating = False
        self.current_video_job = None
        self.video_result = None
        self._last_pct = 0
        self._understand_job = None
        self._maintain_busy = False

        # Build UI (statusbar PEHLE — warna content usay clip kar deta hai)
        self._build_statusbar()
        self._build_layout()
        self._install_scroll_system()

        # Welcome + background services
        self._chat_add(
            "AI",
            "Assalam-o-Alaikum! Main Hemomemo AI hoon. Aap mujhse kuch bhi "
            "poochein — main 100% local dimagh se jawab dunga. Video banane "
            "ke liye 🎬 Video tab kholein, ya chat me likhein: "
            "'video banao: cat running in rain'. Sab kuch is EXE se chalta hai.\n\n"
            "Made by Hafiz Muhammed Huzaifa Shamim (HMHS) - official HMHS build.",
            "ai")

        # Thread-safe UI dispatcher: worker threads queue callbacks here and
        # the Tk main thread drains them. This also keeps --selftest-server
        # working without a running mainloop.
        self._ui_queue = queue.Queue()
        self.after(30, self._drain_ui_queue)

        self.after(600, self._auto_connect)
        # API server SIRF user ke Server ON button se start hota hai -
        # app khud se koi server/background service nahi chalati.
        self.after(1800, self._ownership_startup_check)
        self.after(3000, self._auto_maintain_tick)

        # Window close
        self.protocol("WM_DELETE_WINDOW", self._on_close)

        _log("Hemomemo Desktop App started (frozen=%s, root=%s)" % (FROZEN, ROOT))

    def _post_ui(self, fn):
        """Queue a callable for the Tk main thread (safe from workers)."""
        try:
            self._ui_queue.put(fn)
        except Exception as e:
            _log(f"UI queue put failed: {e}")

    def _drain_ui_queue(self):
        """Run queued UI callbacks on the Tk main thread."""
        try:
            while True:
                fn = self._ui_queue.get_nowait()
                try:
                    fn()
                except Exception as e:
                    _log(f"UI callback failed: {e}")
        except queue.Empty:
            pass
        try:
            self.after(30, self._drain_ui_queue)
        except Exception:
            pass

    def _set_window_icon(self):
        try:
            ico = _resource("app", "hemomemo.ico")
            if os.path.exists(ico):
                self.iconbitmap(ico)
        except Exception:
            pass

    # ─── Universal scroll: wheel + touch drag on every section ───────

    _SCROLL_EXCLUDE = (tk.Button, tk.Entry, tk.Text, tk.Scale,
                       ttk.Scrollbar, ttk.Combobox, tk.Listbox,
                       ttk.Treeview, ttk.Scale)

    def _install_scroll_system(self):
        try:
            self.bind_all("<MouseWheel>", self._on_global_wheel, add="+")
            self.bind_all("<ButtonPress-1>", self._on_global_press, add="+")
            self.bind_all("<B1-Motion>", self._on_global_drag, add="+")
            self.bind_all("<ButtonRelease-1>", self._on_global_release,
                          add="+")
        except Exception:
            pass

    def _current_scroll_canvas(self):
        key = getattr(self, "_current_page", "chat")
        page = self.pages.get(key)
        if isinstance(page, ScrollableFrame):
            return page.canvas
        if key == "chat":
            return getattr(self, "chat_canvas", None)
        if key == "video":
            return getattr(self, "_video_canvas", None)
        return None

    def _on_global_wheel(self, event):
        try:
            if isinstance(event.widget, self._SCROLL_EXCLUDE):
                return None
            canvas = self._current_scroll_canvas()
            if canvas is None:
                return None
            delta = int(getattr(event, "delta", 0) or 0)
            if not delta:
                return None
            steps = int(-delta / 120) or (-1 if delta > 0 else 1)
            canvas.yview_scroll(steps * 3, "units")
            return "break"
        except Exception:
            return None

    def _on_global_press(self, event):
        try:
            self._drag_canvas = None
            if isinstance(event.widget, self._SCROLL_EXCLUDE):
                return None
            canvas = self._current_scroll_canvas()
            if canvas is None:
                return None
            self._drag_canvas = canvas
            canvas.scan_mark(event.x_root - canvas.winfo_rootx(),
                             event.y_root - canvas.winfo_rooty())
        except Exception:
            self._drag_canvas = None
        return None

    def _on_global_drag(self, event):
        canvas = getattr(self, "_drag_canvas", None)
        if canvas is None:
            return None
        try:
            canvas.scan_dragto(event.x_root - canvas.winfo_rootx(),
                               event.y_root - canvas.winfo_rooty(),
                               gain=1)
        except Exception:
            pass
        return None

    def _on_global_release(self, _event=None):
        self._drag_canvas = None
        return None

    # ─── Layout ──────────────────────────────────────────────────────

    def _build_layout(self):
        # Sidebar
        sidebar = tk.Frame(self, bg=C_PANEL, width=250)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Header
        header = tk.Frame(sidebar, bg=C_WAHEAD, height=100)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="🧠 HEMOMEMO", font=F_H1, bg=C_WAHEAD,
                 fg="white").pack(pady=(24, 4))
        tk.Label(header, text="100% Local AI", font=F_SMALL, bg=C_WAHEAD,
                 fg="#d1e8e2").pack()

        # Nav buttons
        nav_frame = tk.Frame(sidebar, bg=C_PANEL)
        nav_frame.pack(fill="both", expand=True, padx=10, pady=15)

        self.nav_btns = {}
        nav_items = [
            ("chat", "💬", "Chat", C_GOLD),
            ("video", "🎬", "Video", C_VIDEO),
            ("link", "🔗", "Linking", C_ACCENT),
            ("api", "🌐", "API", C_ACCENT),
            ("qanoon", "☪", "QANOON", C_GOLD),
            ("about", "ℹ️", "About", C_DIM),
        ]
        for key, icon, label, color in nav_items:
            btn = tk.Button(nav_frame, text=f"{icon}  {label}",
                            font=F_BOLD, bg=C_CARD2, fg=C_TEXT,
                            relief="flat", cursor="hand2",
                            command=lambda k=key: self._show_page(k),
                            anchor="w", padx=12, pady=11)
            btn.pack(fill="x", pady=3)
            self.nav_btns[key] = btn

        # Bottom of sidebar — connection status
        self.conn_label = tk.Label(sidebar, text="🔗 Linking…",
                                   font=F_SMALL, bg=C_PANEL, fg=C_DIM)
        self.conn_label.pack(side="bottom", pady=10)

        # Main content area
        self.content = tk.Frame(self, bg=C_BG)
        self.content.pack(side="right", fill="both", expand=True)

        # Pages container. Chat/video have their own message canvases; the
        # remaining sections get a shared scrollbar + wheel + touch scroll.
        self.pages = {}
        scroll_keys = ("link", "api", "qanoon", "about")
        for key in ("chat", "video", "link", "api", "qanoon", "about"):
            if key in scroll_keys:
                page = ScrollableFrame(self.content, bg=C_BG)
            else:
                page = tk.Frame(self.content, bg=C_BG)
            page.place(x=0, y=0, relwidth=1, relheight=1)
            self.pages[key] = page

        self._build_chat_page()
        self._build_video_page()
        self._build_link_page()
        self._build_api_page()
        self._build_qanoon_page()
        self._build_about_page()

        for key in scroll_keys:
            page = self.pages[key]
            if isinstance(page, ScrollableFrame):
                page.enable_scroll_children()

        self._show_page("chat")

    def _show_page(self, key: str):
        self._current_page = key
        nav_color = {"chat": C_GOLD, "video": C_VIDEO, "link": C_ACCENT,
                     "api": C_ACCENT, "qanoon": C_GOLD, "about": C_DIM}
        for k, btn in self.nav_btns.items():
            if k == key:
                btn.configure(bg=C_CARD, fg=nav_color.get(key, C_GOLD))
            else:
                btn.configure(bg=C_CARD2, fg=C_TEXT)

        for k, page in self.pages.items():
            if k == key:
                page.tkraise()
            else:
                page.lower()

        if key == "link":
            self._refresh_link_status()
        elif key == "api":
            self._refresh_api()
        elif key == "qanoon":
            self._refresh_qanoon()
        elif key == "about":
            self._refresh_about()

        # Focus sahi input par — videos/API pages par typing seedha chale
        try:
            if key == "chat":
                self.chat_input.focus_set()
            elif key == "video":
                self.vid_prompt.focus_set()
            elif key == "api":
                self.api_email.focus_set()
        except Exception:
            pass

    # ─── Statusbar ──────────────────────────────────────────────────

    def _build_statusbar(self):
        bar = tk.Frame(self, bg=C_BORDER, height=28)
        bar.pack(side="bottom", fill="x")
        bar.pack_propagate(False)
        self.status_var = tk.StringVar(value="Hemomemo AI ready — 100% local")
        tk.Label(bar, textvariable=self.status_var, font=F_SMALL,
                 bg=C_BORDER, fg=C_DIM, anchor="w").pack(side="left", padx=10)
        self.server_var = tk.StringVar(value="API: starting…")
        tk.Label(bar, textvariable=self.server_var, font=F_SMALL,
                 bg=C_BORDER, fg=C_DIM).pack(side="right", padx=10)
        self.server_toggle_btn = tk.Button(
            bar, text="🌐 Server: …", font=F_SMALL, bg=C_WARNING,
            fg="white", relief="flat", cursor="hand2",
            command=self._toggle_api_server, padx=8, pady=0)
        self.server_toggle_btn.pack(side="right", padx=(0, 4))
        tk.Label(bar, text="HMHS", font=("Segoe UI", 8, "bold"),
                 bg=C_BORDER, fg=C_GOLD).pack(side="right", padx=(0, 6))

    def _set_status(self, msg: str):
        self.status_var.set(msg)

    def _ownership_startup_check(self):
        """Official HMHS build verify karo (background, UI block nahi)."""
        if owner_guard is None:
            return
        try:
            st = owner_guard.quick_status()
            state = str(st.get("state", "unsealed")).upper()
            if st.get("official"):
                self._set_status("Official HMHS build verified - 100% local")
            else:
                self._set_status(
                    f"WARNING: {state} build - original owner: HMHS")
        except Exception as e:
            _log(f"ownership check: {e}")

    def _set_server_status(self, msg: str):
        self.server_var.set(msg)
        try:
            if getattr(self, "api_server_label", None) is not None:
                self.api_server_label.configure(text=msg)
        except Exception:
            pass

    # ═════════════════════════════════════════════════════════════════
    # CHAT PAGE
    # ═════════════════════════════════════════════════════════════════

    def _build_chat_page(self):
        f = self.pages["chat"]

        # Header
        hdr = tk.Frame(f, bg=C_WAHEAD, height=60)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)
        tk.Label(hdr, text="💬 Hemomemo Chat", font=F_H2, bg=C_WAHEAD,
                 fg="white").pack(side="left", padx=15, pady=15)
        tk.Button(hdr, text="🧹 Clear", font=F_SMALL, bg=C_CARD2, fg=C_TEXT,
                  relief="flat", command=self._chat_clear).pack(
                      side="right", padx=(0, 8), pady=15)
        tk.Button(hdr, text="🔄 Reload", font=F_SMALL, bg=C_GOLD, fg="white",
                  relief="flat", command=self._reload_brain).pack(
                      side="right", padx=15, pady=15)

        # Beautiful Input area — PEHLE pack hota hai taake kabhi hidden/clipped na ho
        input_frame = tk.Frame(f, bg=C_PANEL, height=90)
        input_frame.pack(side="bottom", fill="x")
        input_frame.pack_propagate(False)

        # Beautiful input container
        input_container = tk.Frame(input_frame, bg=C_CHAT_INPUT, relief="sunken", bd=2)
        input_container.pack(fill="x", padx=8, pady=6)

        self.chat_input = tk.Text(input_container, height=3, font=F_CHAT,
                                  bg=C_CHAT_INPUT, fg=C_TEXT, relief="flat",
                                  padx=16, pady=12, wrap="word",
                                  insertbackground=C_ACCENT, selectbackground=C_ACCENT_LIGHT,
                                  spacing1=4, spacing3=4)
        self.chat_input.pack(side="left", fill="both", expand=True)

        # Beautiful send button
        send_btn = tk.Button(input_container, text="📤 Bhejo ➤", font=F_BOLD,
                             bg=C_ACCENT, fg="white", relief="flat",
                             cursor="hand2", command=self._chat_send,
                             padx=20, pady=8, activebackground=C_ACCENT_DARK)
        send_btn.pack(side="right", padx=8, pady=6)

        # Character counter
        self.char_counter = tk.Label(input_container, text="0/500", font=F_SMALL,
                                    bg=C_CHAT_INPUT, fg=C_DIM, anchor="e")
        self.char_counter.pack(side="right", padx=(0, 8))

        # Bind events
        self.chat_input.bind("<Return>", self._chat_enter)
        self.chat_input.bind("<KeyRelease>", self._on_chat_input_changed)
        self.chat_input.bind("<<Paste>>", self._on_chat_input_changed)
        self.chat_input.bind("<FocusIn>", self._on_chat_focus_in)
        self.chat_input.bind("<FocusOut>", self._on_chat_focus_out)
        self.chat_input.focus_set()

        # Chat canvas (input ke baad — baqi jagah canvas leta hai)
        self.chat_canvas = tk.Canvas(f, bg=C_BG, highlightthickness=0)
        self.chat_canvas.pack(side="left", fill="both", expand=True)
        chat_scroll = ttk.Scrollbar(f, orient="vertical",
                                    command=self.chat_canvas.yview)
        chat_scroll.pack(side="right", fill="y")
        self.chat_canvas.configure(yscrollcommand=chat_scroll.set)
        self.chat_inner = tk.Frame(self.chat_canvas, bg=C_BG)
        self._chat_window = self.chat_canvas.create_window(
            (0, 0), window=self.chat_inner, anchor="nw")
        self.chat_inner.bind(
            "<Configure>",
            lambda e: self.chat_canvas.configure(
                scrollregion=self.chat_canvas.bbox("all")))
        self.chat_canvas.bind(
            "<Configure>",
            lambda e: self.chat_canvas.itemconfigure(
                self._chat_window, width=e.width))

    def _chat_thinking_start(self):
        """Naya animated soch-bubble shuru karo (real stages ke liye)."""
        self._chat_thinking_stop()
        tb = ThinkingBubble(self, self.chat_inner)
        self._thinking_bubble = tb
        self._thinking = tb.label
        return tb

    def _chat_thinking_stop(self):
        tb = getattr(self, "_thinking_bubble", None)
        if tb is not None:
            try:
                tb.stop()
            except Exception:
                pass
        self._thinking_bubble = None
        self._thinking = None

    def _chat_add(self, who: str, text: str, tag: str = "ai") -> tk.Label:
        bubble = tk.Frame(self.chat_inner, bg=C_BG)
        bubble.pack(fill="x", padx=10, pady=5)

        bg = C_USERBG if who == "You" else C_AIBG
        parts = self._split_code_blocks(text) if "```" in text else []
        has_code = any(kind == "code" for kind, _ in parts)

        if who == "You" or not has_code:
            lbl = tk.Label(bubble, text=f"{who}: {text}", font=F_FONT,
                           bg=bg, fg=C_TEXT, wraplength=760, justify="left",
                           padx=12, pady=8, anchor="w")
            lbl.pack(fill="x")
            lbl._bubble = bubble
            self.after(50, lambda: self.chat_canvas.yview_moveto(1.0))
            return lbl

        # AI reply with fenced code blocks → real code panel + Copy button.
        header = tk.Label(bubble, text="AI:", font=F_BOLD, bg=bg, fg=C_TEXT,
                          anchor="w", padx=12, pady=8)
        header.pack(fill="x")
        header._bubble = bubble
        bubble._header_label = header

        for kind, payload in parts:
            if kind == "text":
                seg = payload.strip("\n")
                if not seg.strip():
                    continue
                tk.Label(bubble, text=seg, font=F_FONT, bg=bg, fg=C_TEXT,
                         wraplength=760, justify="left", padx=12, pady=4,
                         anchor="w").pack(fill="x")
            else:
                lang, code = payload
                self._render_code_block(bubble, lang, code)

        self.after(80, lambda: self.chat_canvas.yview_moveto(1.0))
        return header

    @staticmethod
    def _split_code_blocks(text: str):
        """Reply ko text/code hisson me todo (closed ya unclosed fences)."""
        pattern = re.compile(r"```([^\n`]*)\n(.*?)(?:```|$)", re.DOTALL)
        parts = []
        pos = 0
        for m in pattern.finditer(text):
            if m.start() > pos:
                parts.append(("text", text[pos:m.start()]))
            lang = (m.group(1) or "").strip().split(" ")[0]
            code = m.group(2).rstrip("\n")
            parts.append(("code", (lang, code)))
            pos = m.end()
        if pos < len(text):
            parts.append(("text", text[pos:]))
        return parts

    def _render_code_block(self, parent, lang: str, code: str):
        """Dark code panel + copy button (code bina backticks ke copy hota hai)."""
        code = code if code.strip() else "(empty code block)"
        lang = (lang or "code").lower()
        lines = code.count("\n") + 1

        frame = tk.Frame(parent, bg="#0f1720", bd=0,
                         highlightbackground="#2b3a4a", highlightthickness=1)
        frame.pack(fill="x", padx=12, pady=6)

        head = tk.Frame(frame, bg="#16212c")
        head.pack(fill="x")
        tk.Label(head, text=f"  {lang.upper()}   •   {lines} lines",
                 font=("Segoe UI", 8, "bold"), bg="#16212c",
                 fg="#7fd1ff", anchor="w").pack(side="left", pady=4)

        btn = tk.Button(head, text="📋 Copy", font=("Segoe UI", 8, "bold"),
                        bg=C_ACCENT, fg="white", activebackground=C_ACCENT_DARK,
                        activeforeground="white", relief="flat", cursor="hand2",
                        padx=10, pady=2, bd=0)
        btn.configure(command=lambda c=code, b=btn: self._copy_code(c, b))
        btn.pack(side="right", padx=6, pady=4)

        body = tk.Frame(frame, bg="#0f1720")
        body.pack(fill="x")
        txt = tk.Text(body, height=max(2, min(lines, 16)),
                      font=("Consolas", 9), bg="#0f1720", fg="#e6edf3",
                      insertbackground="#e6edf3", selectbackground="#264f78",
                      relief="flat", wrap="none", padx=10, pady=8, bd=0)
        txt.insert("1.0", code)
        txt.configure(state="disabled")
        ys = ttk.Scrollbar(body, orient="vertical", command=txt.yview)
        xs = ttk.Scrollbar(body, orient="horizontal", command=txt.xview)
        txt.configure(yscrollcommand=ys.set, xscrollcommand=xs.set)
        txt.grid(row=0, column=0, sticky="nsew")
        ys.grid(row=0, column=1, sticky="ns")
        xs.grid(row=1, column=0, sticky="ew")
        body.grid_columnconfigure(0, weight=1)

    def _copy_code(self, code: str, btn=None):
        """Code ko clipboard me daalo aur button par confirmation dikhao."""
        try:
            self.clipboard_clear()
            self.clipboard_append(code)
            self.update_idletasks()
            if btn is not None and btn.winfo_exists():
                btn.configure(text="✅ Copied!", bg=C_SUCCESS)
                self.after(1600, lambda b=btn: self._reset_copy_btn(b))
        except Exception:
            pass

    def _reset_copy_btn(self, btn):
        try:
            if btn.winfo_exists():
                btn.configure(text="📋 Copy", bg=C_ACCENT)
        except Exception:
            pass

    def _chat_enter(self, event):
        if event.state & 0x0001:  # Shift+Enter → newline
            return None
        self._chat_send()
        return "break"

    def _chat_send(self):
        text = self.chat_input.get("1.0", "end-1c").strip()
        if not text:
            return
        self.chat_input.delete("1.0", "end")
        self._chat_add("You", text, "user")

        # AI Chat Understanding - user ki intent ko samjhe
        chat_intent = self._understand_chat_intent(text)
        
        # Update chat context
        self._update_chat_context(text, chat_intent)
        
        # Video intent → Video tab ko actually seed karo
        if chat_intent.get("video_intent"):
            prompt = (chat_intent.get("extracted_prompt") or text).strip()
            try:
                self.vid_prompt.delete("1.0", "end")
                self.vid_prompt.insert("1.0", prompt)
                self._show_page("video")
                self._video_understand()
                self._chat_add(
                    "AI", "🎬 Video tab ready — prompt set:\n"
                          f"{prompt}\n\nDuration/voice check kar ke "
                          "'🚀 Generate Video' dabayein. Har generate par "
                          "naya video banega (same prompt bhi alag).",
                    "ai")
            except Exception as e:
                self._chat_add("AI", f"Video tab kholne me masla: {e}", "ai")
            return

        # Coding intent → local Coding-AI se code-block jawab (Copy button ke
        # sath). Yahan early return NAHI — neeche chat_once chalega.
        
        # API intent → API page kholein
        if chat_intent.get("api_intent"):
            self._chat_add(
                "AI", "🌐 API page khul raha hai — signup/signin karke apni key lein.",
                "ai")
            self.after(500, self._show_page, "api")
            return

        # Context-aware AI response
        context_aware_prompt = self._build_context_aware_prompt(text, chat_intent)

        tb = self._chat_thinking_start()

        def work():
            try:
                from model.generate import chat_once
                from model.sampling_config import (get_temperature,
                                                   get_top_p)
                reply, meta = chat_once(
                    context_aware_prompt, meta=True, progress=tb.push,
                    temperature=get_temperature(), top_p=get_top_p())
            except Exception as e:
                reply = f"Error: {e}"
            self._post_ui( lambda r=reply: self._chat_done(r, tb))

        threading.Thread(target=work, daemon=True).start()

    def _maybe_seed_video_prompt(self, text: str) -> bool:
        low = text.lower().strip()
        triggers = ("video banao", "video bana", "video generate", "make video",
                    "generate video", "create video", "video create", "video:")
        if not any(t in low for t in triggers):
            return False
        prompt = text
        for t in triggers:
            idx = low.find(t)
            if idx >= 0:
                prompt = text[idx + len(t):].lstrip(" :-\n")
                break
        if not prompt:
            prompt = text
        try:
            self.vid_prompt.delete("1.0", "end")
            self.vid_prompt.insert("1.0", prompt)
            self._show_page("video")
            self._video_understand()
            return True
        except Exception:
            return False

    def _understand_chat_intent(self, text: str) -> Dict[str, Any]:
        """
        AI Chat Understanding - user ki intent ko samjhe jaise video system.
        
        Returns:
            {
                "video_intent": bool,
                "coding_intent": bool, 
                "api_intent": bool,
                "intent_confidence": float,
                "extracted_prompt": str
            }
        """
        low = text.lower().strip()
        intent = {
            "video_intent": False,
            "coding_intent": False,
            "api_intent": False,
            "intent_confidence": 0.0,
            "extracted_prompt": ""
        }
        
        # Video intent detection (video system jaisa)
        video_triggers = [
            "video banao", "video bana", "video generate", "make video",
            "generate video", "create video", "video create", "video:",
            "banao video", "bana video", "video bnana", "video banao",
            "video dekho", "video banana", "video create karo"
        ]
        
        video_found = False
        for trigger in video_triggers:
            if trigger in low:
                video_found = True
                # Extract prompt after trigger
                idx = low.find(trigger)
                extracted = text[idx + len(trigger):].lstrip(" :-\n")
                if extracted:
                    intent["extracted_prompt"] = extracted
                break
        
        if video_found:
            intent["video_intent"] = True
            intent["intent_confidence"] = 0.9
        
        # Coding intent detection
        coding_triggers = [
            "code banao", "code bana", "code generate", "make code",
            "generate code", "create code", "code create", "code:",
            "program banao", "program bana", "coding karo", "code likho",
            "solution banao", "code chahiye", "program chahiye"
        ]
        
        coding_found = False
        for trigger in coding_triggers:
            if trigger in low:
                coding_found = True
                break
        
        if coding_found:
            intent["coding_intent"] = True
            intent["intent_confidence"] = max(intent["intent_confidence"], 0.85)
        
        # API intent detection
        api_triggers = [
            "api key", "api signup", "api signin", "api access",
            "key chahiye", "signup karo", "signin karo", "account banao",
            "api use karna", "api access", "local api", "server chalu"
        ]
        
        api_found = False
        for trigger in api_triggers:
            if trigger in low:
                api_found = True
                break
        
        if api_found:
            intent["api_intent"] = True
            intent["intent_confidence"] = max(intent["intent_confidence"], 0.8)
        
        # High confidence intent found
        if intent["intent_confidence"] > 0.7:
            return intent
        
        # Generic intent analysis based on keywords
        tech_keywords = ["code", "program", "software", "api", "server", "database"]
        video_keywords = ["video", "movie", "film", "animation", "visual"]
        general_keywords = ["help", "how to", "what is", "explain", "tell me"]
        
        tech_score = sum(1 for kw in tech_keywords if kw in low)
        video_score = sum(1 for kw in video_keywords if kw in low)
        general_score = sum(1 for kw in general_keywords if kw in low)
        
        max_score = max(tech_score, video_score, general_score)
        
        if max_score > 0:
            if tech_score == max_score and tech_score > 0:
                intent["coding_intent"] = True
                intent["intent_confidence"] = 0.6
            elif video_score == max_score and video_score > 0:
                intent["video_intent"] = True
                intent["intent_confidence"] = 0.6
        
        return intent

    def _chat_done(self, reply: str, label=None):
        tb = label if isinstance(label, ThinkingBubble) else getattr(
            self, "_thinking_bubble", None)
        if tb is not None:
            try:
                tb.stop()
            except Exception:
                pass
            self._thinking_bubble = None
            self._thinking = None
        elif label is not None:
            # purana label-based raasta (compat)
            bubble = getattr(label, "_bubble", None)
            if bubble is not None:
                try:
                    if bubble.winfo_exists():
                        bubble.destroy()
                except Exception:
                    pass
            if label is getattr(self, "_thinking", None):
                self._thinking = None
        formatted_reply = self._format_ai_response(reply)
        try:
            self._chat_add("AI", formatted_reply, "ai")
        except Exception:
            try:
                self._chat_add("AI", reply, "ai")
            except Exception:
                pass

    def _on_chat_input_changed(self, event=None):
        """Chat input ke changes par character counter update karein."""
        text = self.chat_input.get("1.0", "end-1c")
        char_count = len(text)
        max_chars = 500
        
        # Update character counter
        if char_count > max_chars:
            self.char_counter.configure(text=f"{char_count}/{max_chars}", fg=C_DANGER)
            self.chat_input.configure(state="disabled")
            self.after(100, lambda: self.chat_input.configure(state="normal"))
        else:
            self.char_counter.configure(text=f"{char_count}/{max_chars}", fg=C_DIM)
        
        # Auto-resize text area
        lines = text.split("\n")
        if len(lines) > 6:  # Max 6 lines
            self.chat_input.configure(height=6)
        elif len(lines) > 3:  # Default 3 lines
            self.chat_input.configure(height=len(lines))
        else:
            self.chat_input.configure(height=3)

    def _on_chat_focus_in(self, event=None):
        """Chat input par focus aane par styling update karein."""
        self.chat_input.configure(bg=C_CHAT_INPUT_FOCUS, fg=C_TEXT)
        self.char_counter.configure(fg=C_DIM)

    def _on_chat_focus_out(self, event=None):
        """Chat input se focus jane par styling update karein."""
        self.chat_input.configure(bg=C_CHAT_INPUT, fg=C_TEXT)

    def _format_ai_response(self, reply: str) -> str:
        """AI reply ko safe rakho — code blocks ko bilkul nahi chhedo.

        Pehle wala formatter code ke andar spaces daal deta tha aur "AI:"
        double ho jata tha. Ab code jaisa hai waisa hi copy hota hai.
        """
        if not reply:
            return "Sorry, main samajh nahi paaya."

        reply = reply.strip()

        # Model ke apne prefixes hatao (chat header "AI:" khud lagata hai).
        for prefix in ("Hemomemo AI->", "Hemomemo AI:", "AI:"):
            if reply.startswith(prefix):
                reply = reply[len(prefix):].lstrip()
                break

        # Sirf extra blank lines normalize karo; code untouched.
        reply = re.sub(r"\n{3,}", "\n\n", reply)
        return reply

    def _chat_clear(self):
        """Chat bubbles clear karo (brain/memory safe rehta hai)."""
        self._chat_thinking_stop()
        for child in list(self.chat_inner.winfo_children()):
            try:
                child.destroy()
            except Exception:
                pass
        self._chat_add(
            "AI", "🧹 Chat clear ho gayi. Naya sawal poochein — main yahin hoon.",
            "ai")
        self._set_status("Chat clear ✅")
        
        # Reset chat context
        self._chat_context = {
            "last_intent": None,
            "topic_history": [],
            "user_preferences": {}
        }

    def _update_chat_context(self, text: str, intent: Dict[str, Any]):
        """Chat context ko update karein user ki preferences ke saath."""
        if not hasattr(self, "_chat_context"):
            self._chat_context = {
                "last_intent": None,
                "topic_history": [],
                "user_preferences": {}
            }
        
        # Update last intent
        self._chat_context["last_intent"] = intent
        
        # Add to topic history
        if intent.get("video_intent"):
            topic = "video"
        elif intent.get("coding_intent"):
            topic = "coding"
        elif intent.get("api_intent"):
            topic = "api"
        else:
            topic = "general"
        
        self._chat_context["topic_history"].append({
            "text": text[:100],  # Truncate for memory
            "topic": topic,
            "timestamp": time.time()
        })
        
        # Keep only last 10 topics
        if len(self._chat_context["topic_history"]) > 10:
            self._chat_context["topic_history"] = self._chat_context["topic_history"][-10:]
        
        # Update user preferences
        if topic == "video":
            # Video preferences
            if "fast" in text.lower():
                self._chat_context["user_preferences"]["video_speed"] = "fast"
            elif "slow" in text.lower():
                self._chat_context["user_preferences"]["video_speed"] = "slow"
            if "voice" in text.lower():
                self._chat_context["user_preferences"]["video_voice"] = True
        elif topic == "coding":
            # Coding preferences
            if "python" in text.lower():
                self._chat_context["user_preferences"]["preferred_language"] = "python"
            elif "javascript" in text.lower():
                self._chat_context["user_preferences"]["preferred_language"] = "javascript"
        
        return self._chat_context

    def _build_context_aware_prompt(self, text: str, intent: Dict[str, Any]) -> str:
        """
        Context-aware prompt build karein jaise video system.

        Coding requests ke liye raw text hi bheja jata hai — local coding
        template prompt ko docstring/comment me quote karta hai, is liye
        andar "[Coding context: ...]" jaisa kachra nahi jana chahiye.
        """
        if intent.get("coding_intent"):
            return text

        context_prompt = text
        
        # Add context if available
        if hasattr(self, "_chat_context"):
            context = self._chat_context
            
            # Add topic context
            if context.get("topic_history"):
                last_topic = context["topic_history"][-1]["topic"]
                if last_topic == "video":
                    context_prompt += " [Video context: User is interested in video generation]"
                elif last_topic == "coding":
                    context_prompt += " [Coding context: User is interested in programming]"
                elif last_topic == "api":
                    context_prompt += " [API context: User is interested in local API usage]"
            
            # Add user preferences
            prefs = context.get("user_preferences", {})
            if prefs:
                pref_context = " [User preferences: "
                pref_items = []
                for key, value in prefs.items():
                    pref_items.append(f"{key}={value}")
                if pref_items:
                    context_prompt += pref_context + ", ".join(pref_items) + "]"
        
        # Add intent-specific context
        if intent.get("video_intent"):
            context_prompt += " [Intent: User wants to create a video]"
        elif intent.get("coding_intent"):
            context_prompt += " [Intent: User wants help with coding]"
        elif intent.get("api_intent"):
            context_prompt += " [Intent: User wants API access]"
        
        return context_prompt

    def _get_chat_context_summary(self) -> str:
        """Chat context ka summary return karein."""
        if not hasattr(self, "_chat_context"):
            return "No context available"
        
        context = self._chat_context
        summary = []
        
        if context.get("topic_history"):
            summary.append(f"Recent topics: {[t['topic'] for t in context['topic_history'][-3:]]}")
        
        if context.get("user_preferences"):
            summary.append(f"User preferences: {context['user_preferences']}")
        
        return " | ".join(summary) if summary else "No context available"

    def _reload_brain(self):
        self._set_status("Brain reload…")
        try:
            from core import hub as _hub
            _hub.save_light()
            self._set_status("Brain reloaded ✅")
        except Exception as e:
            self._set_status(f"Reload failed: {e}")
    # ═════════════════════════════════════════════════════════════════
    # VIDEO PAGE (main feature — text to video + modify)
    # ═════════════════════════════════════════════════════════════════

    def _build_video_page(self):
        f = self.pages["video"]

        # Scrollable container
        self._video_canvas = canvas = tk.Canvas(f, bg=C_BG, highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=True)
        vsb = ttk.Scrollbar(f, orient="vertical", command=canvas.yview)
        vsb.pack(side="right", fill="y")
        canvas.configure(yscrollcommand=vsb.set)
        inner = tk.Frame(canvas, bg=C_BG)
        self._video_inner_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        inner.bind("<Configure>",
                   lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>",
                    lambda e: canvas.itemconfigure(self._video_inner_id, width=e.width))

        # ── Header card ──────────────────────────────────────────
        card = self._vcard(inner, 0, col=C_VIDEO)
        tk.Label(card, text="🎬 Text-to-Video AI Studio", font=F_H1,
                 bg=C_CARD, fg=C_VIDEO).pack(anchor="w", padx=16, pady=(14, 2))
        tk.Label(card, text="AI prompt khud samajhta hai — subject, video type, "
                            "scenes, lighting, camera aur motion effects. "
                            f"{self._safe_lib_line()} • max 5 minute • MP4 + "
                            "local AI voice. 100% local, koi AI API nahi. "
                            "Har generate par naya video (same prompt bhi alag) — "
                            "graphic motion, holographic, matrix, fractal, fluid, "
                            "glitch, cyber, quantum aur cinematic sab styles.",
                 font=F_FONT, bg=C_CARD, fg=C_TEXT, wraplength=940,
                 justify="left").pack(fill="x", padx=16, pady=(2, 14))

        # ── Prompt card ─────────────────────────────────────────
        card2 = self._vcard(inner, 1)
        tk.Label(card2, text="📝 Video Prompt (kya banana hai?)", font=F_BOLD,
                 bg=C_CARD, fg=C_TEXT).pack(anchor="w", padx=16, pady=(14, 4))
        self.vid_prompt = tk.Text(card2, height=4, font=F_FONT, bg=C_CARD2,
                                  fg=C_TEXT, relief="flat", padx=12, pady=8,
                                  wrap="word")
        self.vid_prompt.pack(fill="x", padx=16, pady=(0, 8))
        self.vid_prompt.insert(
            "1.0",
            "A cat fighting with dog in heavy rain at night, cinematic lighting, "
            "dramatic action scene, ultra realistic detailed fur")
        self.vid_prompt.bind("<KeyRelease>", self._on_prompt_changed)
        self.vid_prompt.bind("<<Paste>>", self._on_prompt_changed)

        # Example chips
        ex = tk.Frame(card2, bg=C_CARD)
        ex.pack(fill="x", padx=16, pady=(0, 12))
        tk.Label(ex, text="Try:", font=F_SMALL, bg=C_CARD, fg=C_DIM).pack(side="left")
        examples = [
            ("🐉 Dragon", "A dragon flying over a fantasy castle at sunset, epic cinematic"),
            ("🚀 Space", "A rocket launching into deep space with nebula and stars, 4K"),
            ("🌊 Ocean", "A dolphin jumping out of the ocean at golden hour, slow motion"),
            ("🌈 Hologram", "holographic cyber interface floating in a dark lab, neon glow"),
            ("🔷 Fractal", "fractal mandelbrot infinite zoom, psychedelic colors"),
            ("🟩 Matrix", "matrix digital rain code, green symbols falling, cyberpunk"),
            ("🌀 Fluid", "fluid ink paint marbling, swirling colors, abstract art"),
            ("⚡ VFX", "visual effects shockwave energy burst, cinematic particles"),
        ]
        for label, text in examples:
            tk.Button(ex, text=label, font=F_SMALL, bg=C_CARD2, fg=C_TEXT,
                      relief="flat", cursor="hand2",
                      command=lambda t=text: self._set_prompt(t)).pack(
                          side="left", padx=(6, 0), ipadx=6, ipady=2)

        # ── Controls row ────────────────────────────────────────
        ctrl = tk.Frame(inner, bg=C_BG)
        ctrl.pack(fill="x", padx=16, pady=10)

        dur_frame = tk.Frame(ctrl, bg=C_CARD)
        dur_frame.pack(side="left", fill="x", expand=True, padx=(0, 8))
        tk.Label(dur_frame, text="⏱ Duration (sec, max 300 = 5 min)",
                 font=F_FONT, bg=C_CARD, fg=C_TEXT).pack(
                     anchor="w", padx=12, pady=(12, 4))
        self.vid_dur = tk.Spinbox(dur_frame, from_=5, to=300, increment=5,
                                  font=F_FONT, bg=C_CARD2, fg=C_TEXT,
                                  relief="flat", width=10,
                                  textvariable=tk.StringVar(value="10"))
        self.vid_dur.pack(anchor="w", padx=12, pady=(0, 12))

        res_frame = tk.Frame(ctrl, bg=C_CARD)
        res_frame.pack(side="left", fill="x", expand=True, padx=8)
        tk.Label(res_frame, text="🖼 Resolution", font=F_FONT,
                 bg=C_CARD, fg=C_TEXT).pack(anchor="w", padx=12, pady=(12, 4))
        self.vid_res = ttk.Combobox(res_frame, font=F_FONT, state="readonly",
                                    values=["1280x720", "1920x1080",
                                            "2560x1440", "3840x2160"])
        self.vid_res.set("1280x720")
        self.vid_res.pack(anchor="w", padx=12, pady=(0, 12))

        fps_frame = tk.Frame(ctrl, bg=C_CARD)
        fps_frame.pack(side="left", fill="x", expand=True, padx=8)
        tk.Label(fps_frame, text="⚡ FPS", font=F_FONT, bg=C_CARD,
                 fg=C_TEXT).pack(anchor="w", padx=12, pady=(12, 4))
        self.vid_fps = tk.Spinbox(fps_frame, from_=24, to=60, increment=6,
                                  font=F_FONT, bg=C_CARD2, fg=C_TEXT,
                                  relief="flat", width=10,
                                  textvariable=tk.StringVar(value="30"))
        self.vid_fps.pack(anchor="w", padx=12, pady=(0, 12))

        quality_frame = tk.Frame(ctrl, bg=C_CARD)
        quality_frame.pack(side="left", fill="x", expand=True, padx=(8, 0))
        tk.Label(quality_frame, text="✨ Quality", font=F_FONT,
                 bg=C_CARD, fg=C_TEXT).pack(anchor="w", padx=12, pady=(12, 4))
        self.vid_quality = ttk.Combobox(
            quality_frame, font=F_FONT, state="readonly",
            values=["ultra", "high", "medium", "low"])
        self.vid_quality.set("high")
        self.vid_quality.pack(anchor="w", padx=12, pady=(0, 12))

        # ── Voice ───────────────────────────────────────────────
        voice_frame = tk.Frame(inner, bg=C_CARD)
        voice_frame.pack(fill="x", padx=16, pady=(0, 10))
        self.vid_voice_var = tk.BooleanVar(value=True)
        tk.Checkbutton(voice_frame, text="🔊 AI Voice (local narration)",
                       variable=self.vid_voice_var, font=F_FONT,
                       bg=C_CARD, fg=C_TEXT, selectcolor=C_CARD2).pack(
                           anchor="w", padx=16, pady=(10, 2))
        tk.Label(voice_frame,
                 text="Narration text (khaali chhorein to AI khud likhega):",
                 font=F_SMALL, bg=C_CARD, fg=C_DIM).pack(
                     anchor="w", padx=16, pady=(2, 2))
        self.vid_voice_text = tk.Text(voice_frame, height=2, font=F_SMALL,
                                      bg=C_CARD2, fg=C_TEXT, relief="flat",
                                      padx=10, pady=6, wrap="word")
        self.vid_voice_text.pack(fill="x", padx=16, pady=(0, 10))

        # ── Buttons ─────────────────────────────────────────────
        btn_frame = tk.Frame(inner, bg=C_BG)
        btn_frame.pack(fill="x", padx=16, pady=10)

        self.vid_gen_btn = tk.Button(btn_frame, text="🚀 Generate Video",
                                     font=F_BOLD, bg=C_VIDEO, fg="white",
                                     relief="flat", cursor="hand2",
                                     command=self._video_generate,
                                     padx=20, pady=12)
        self.vid_gen_btn.pack(side="left", padx=(0, 8))

        self.vid_prev_btn = tk.Button(btn_frame, text="🖼 Preview",
                                      font=F_BOLD, bg=C_GOLD, fg="white",
                                      relief="flat", cursor="hand2",
                                      command=self._video_preview,
                                      padx=16, pady=12)
        self.vid_prev_btn.pack(side="left", padx=(0, 8))

        self.vid_cancel_btn = tk.Button(btn_frame, text="⏹ Cancel",
                                        font=F_BOLD, bg=C_DANGER, fg="white",
                                        relief="flat", cursor="hand2",
                                        command=self._video_cancel,
                                        padx=14, pady=12)
        self.vid_cancel_btn.pack(side="left", padx=(0, 8))
        self.vid_cancel_btn.pack_forget()

        tk.Button(btn_frame, text="🗂 Open Folder", font=F_BOLD,
                  bg=C_CARD2, fg=C_TEXT, relief="flat",
                  command=self._video_open_folder).pack(side="left", ipady=6)

        # ── Progress ────────────────────────────────────────────
        self.vid_pct_label = tk.Label(inner, text="0%", font=F_BOLD,
                                      bg=C_BG, fg=C_VIDEO, anchor="w")
        self.vid_pct_label.pack(fill="x", padx=16, pady=(10, 0))
        self.vid_pct_label.pack_forget()

        self.vid_progress = ttk.Progressbar(inner, mode="determinate",
                                            maximum=100)
        self.vid_progress.pack(fill="x", padx=16, pady=(4, 4))
        self.vid_progress.pack_forget()

        self.vid_status = tk.Label(inner, text="", font=F_SMALL,
                                   bg=C_BG, fg=C_DIM, anchor="w")
        self.vid_status.pack(fill="x", padx=16, pady=(0, 4))
        self.vid_status.pack_forget()

        self.vid_eta = tk.Label(inner, text="", font=F_SMALL,
                                bg=C_BG, fg=C_GOLD, anchor="w")
        self.vid_eta.pack(fill="x", padx=16, pady=(0, 10))
        self.vid_eta.pack_forget()

        # ── AI summary ──────────────────────────────────────────
        self.ai_summary_card = self._vcard(inner, 2)
        tk.Label(self.ai_summary_card, text="🧠 AI Samajh (Prompt Understanding)",
                 font=F_BOLD, bg=C_CARD, fg=C_GOLD).pack(
                     anchor="w", padx=16, pady=(14, 4))
        self.ai_summary_text = tk.Label(
            self.ai_summary_card,
            text="Prompt enter karein taake AI samajh sake.",
            font=F_SMALL, bg=C_CARD, fg=C_DIM,
            justify="left", wraplength=940)
        self.ai_summary_text.pack(fill="x", padx=16, pady=(2, 14))
        self.ai_summary_card.pack_forget()

        # ── Result ──────────────────────────────────────────────
        self.result_card = self._vcard(inner, 3)
        tk.Label(self.result_card, text="📤 Result", font=F_BOLD,
                 bg=C_CARD, fg=C_TEXT).pack(anchor="w", padx=16, pady=(14, 4))
        self.result_text = tk.Label(self.result_card, text="", font=F_SMALL,
                                    bg=C_CARD, fg=C_DIM, justify="left",
                                    wraplength=940)
        self.result_text.pack(fill="x", padx=16, pady=(2, 8))

        self.prev_frame = tk.Frame(self.result_card, bg=C_CARD2,
                                   relief="sunken", bd=1)
        self.prev_frame.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        self.prev_label = tk.Label(self.prev_frame, text="No preview yet",
                                   bg=C_CARD2, fg=C_DIM, font=F_SMALL,
                                   height=8)
        self.prev_label.pack(fill="both", expand=True, padx=10, pady=10)

        actions = tk.Frame(self.result_card, bg=C_CARD)
        actions.pack(fill="x", padx=16, pady=(0, 14))
        self.play_btn = tk.Button(actions, text="▶ Play Video", font=F_BOLD,
                                  bg=C_GOLD, fg="white", relief="flat",
                                  cursor="hand2", command=self._video_play,
                                  padx=16, pady=10)
        self.play_btn.pack(side="left", padx=(0, 8))
        self.download_btn = tk.Button(actions, text="⬇ Download MP4 (Save As)",
                                      font=F_BOLD, bg=C_ACCENT, fg="white",
                                      relief="flat", cursor="hand2",
                                      command=self._video_download,
                                      padx=18, pady=10)
        self.download_btn.pack(side="left", padx=(0, 8))
        tk.Button(actions, text="🗂 Folder", font=F_BOLD, bg=C_CARD2,
                  fg=C_TEXT, relief="flat",
                  command=self._video_open_folder).pack(side="left")

        self.result_card.pack_forget()

        # ── Modify existing video ───────────────────────────────
        self.modify_card = self._vcard(inner, 4)
        tk.Label(self.modify_card,
                 text="✏️ Video Modify (naye prompt se change karein)",
                 font=F_BOLD, bg=C_CARD, fg=C_VIDEO).pack(
                     anchor="w", padx=16, pady=(14, 4))
        tk.Label(self.modify_card,
                 text="Video generate hone ke baad yahan likhein: "
                      "'is video mein sunset add karo, music slow karo' waghera.",
                 font=F_SMALL, bg=C_CARD, fg=C_DIM, wraplength=900,
                 justify="left").pack(anchor="w", padx=16, pady=(0, 6))
        self.modify_prompt = tk.Text(self.modify_card, height=3, font=F_FONT,
                                     bg=C_CARD2, fg=C_TEXT, relief="flat",
                                     padx=10, pady=8, wrap="word")
        self.modify_prompt.pack(fill="x", padx=16, pady=(0, 8))
        self.vid_modify_btn = tk.Button(
            self.modify_card, text="🎬 Apply Change & Re-Render",
            font=F_BOLD, bg=C_VIDEO, fg="white", relief="flat",
            cursor="hand2", command=self._video_modify, padx=16, pady=10)
        self.vid_modify_btn.pack(anchor="w", padx=16, pady=(0, 14))
        self.modify_card.pack_forget()

        # Pehli baar Video tab khulte hi AI prompt samajh kar summary dikhaye
        self.after(400, self._video_understand)

    def _vcard(self, parent, row: int, col: str = None) -> tk.Frame:
        card = tk.Frame(parent, bg=C_CARD, relief="ridge", bd=1)
        card.pack(fill="x", padx=16, pady=8)
        if col:
            tk.Frame(card, bg=col, height=4).pack(fill="x")
        return card

    def _video_mousewheel(self, event):
        # Kept for compatibility; app-wide scroll system handles the wheel.
        return None

    def _set_prompt(self, text: str):
        self.vid_prompt.delete("1.0", "end")
        self.vid_prompt.insert("1.0", text)
        self._video_understand()

    def _on_prompt_changed(self, event=None):
        if self._understand_job:
            try:
                self.after_cancel(self._understand_job)
            except Exception:
                pass
        self._understand_job = self.after(450, self._video_understand)

    # ── Video: AI understand prompt ───────────────────────────────
    def _video_understand(self, *args):
        self._understand_job = None
        prompt = self.vid_prompt.get("1.0", "end-1c").strip()
        if not prompt:
            self.ai_summary_card.pack_forget()
            return
        try:
            specs = self.ai.understand_prompt(prompt)
            subjects = specs.get("subjects") or [specs.get("subject", "?")]
            summary = (
                f"• Subject: {', '.join(subjects)}\n"
                f"• Action: {specs['action']}  |  Category: {specs['category']}\n"
                f"• Video Type: {specs['video_type_id']}\n"
                f"• Lighting: {specs['lighting']}  |  Camera: {specs['camera']}  "
                f"|  Grade: {specs['grade']}\n"
                f"• Scenes: {specs['num_scenes']}  |  AI plan: {specs['duration']:.0f}s  "
                f"|  {specs['resolution']}  |  {specs['fps']} FPS  "
                f"(neeche ke controls final hain)\n"
                f"• Motion Effects: {', '.join(specs['motion_effects'])}\n"
                f"• Voice: {specs['voice_text'][:100]}…"
            )
            self.ai_summary_text.configure(text=summary)
            self.ai_summary_card.pack(fill="x", padx=16, pady=8)
            self._refresh_video_scroll()
        except Exception as e:
            _log(f"understand: {e}")

    def _refresh_video_scroll(self):
        try:
            self.pages["video"].update_idletasks()
            self._video_canvas.configure(
                scrollregion=self._video_canvas.bbox("all"))
        except Exception:
            pass

    # ── Video: Preview ────────────────────────────────────────────
    def _video_preview(self):
        prompt = self.vid_prompt.get("1.0", "end-1c").strip()
        if not prompt:
            messagebox.showwarning("Prompt chahiye", "Pehle prompt likhein.")
            return
        self.vid_prev_btn.configure(state="disabled", text="🖼…")
        self.prev_label.configure(text="🖼 Preview generate ho raha hai…")
        self.result_card.pack(fill="x", padx=16, pady=8)

        def work():
            try:
                prev_path = self.video_engine.preview_frame(prompt, 960, 540)
                self._post_ui( lambda p=prev_path: self._video_preview_done(p))
            except Exception as e:
                self._post_ui( lambda e=e: self._video_preview_fail(e))

        threading.Thread(target=work, daemon=True).start()

    def _video_preview_done(self, png_path):
        try:
            import PIL.Image
            import PIL.ImageTk
            im = PIL.Image.open(png_path)
            im.thumbnail((720, 405))
            self._prev_img = PIL.ImageTk.PhotoImage(im)
            self.prev_label.configure(image=self._prev_img, text="")
            self.vid_status.configure(
                text="✅ Preview ready — full MP4 ke liye 'Generate Video'.",
                fg=C_GOLD)
            self.vid_status.pack(fill="x", padx=16, pady=(0, 8))
        except Exception as e:
            self.prev_label.configure(text=f"Preview error: {e}")
        self.vid_prev_btn.configure(state="normal", text="🖼 Preview")
        self._refresh_video_scroll()

    def _video_preview_fail(self, e):
        self.prev_label.configure(text=f"Preview failed: {e}")
        self.vid_prev_btn.configure(state="normal", text="🖼 Preview")

    # ── Video: Generate ───────────────────────────────────────────
    def _video_generate(self):
        if self.is_generating:
            messagebox.showwarning("Generation in progress",
                                   "Pehle wali video generate ho rahi hai.")
            return
        prompt = self.vid_prompt.get("1.0", "end-1c").strip()
        if not prompt:
            messagebox.showwarning("Prompt chahiye", "Pehle prompt likhein.")
            return

        try:
            duration = float(self.vid_dur.get())
        except Exception:
            duration = 10.0
        duration = max(5.0, min(300.0, duration))
        w, h = self._parse_res(self.vid_res.get())
        try:
            fps = int(self.vid_fps.get())
        except Exception:
            fps = 30
        fps = max(24, min(60, fps))
        quality = self.vid_quality.get() or "high"
        voice = bool(self.vid_voice_var.get())
        voice_text = self.vid_voice_text.get("1.0", "end-1c").strip() or None

        self._begin_generation("🧠 AI prompt samajh raha hai…")
        start_time = time.time()

        def work():
            try:
                def progress(pct, status):
                    self._post_ui( lambda: self._video_progress_update(pct, status))

                def eta(secs):
                    self._post_ui( lambda: self._video_eta_update(secs, start_time))

                result = self.video_engine.generate_from_prompt(
                    prompt=prompt,
                    duration=duration,
                    width=w, height=h, fps=fps,
                    quality=quality,
                    enable_voice=voice,
                    voice_text=voice_text,
                    progress_callback=progress,
                    eta_callback=eta,
                )
                self._post_ui( lambda r=result: self._video_done(r))
            except Exception as e:
                self._post_ui( lambda e=e: self._video_fail(str(e)))

        threading.Thread(target=work, daemon=True).start()

    def _begin_generation(self, label: str):
        self.is_generating = True
        self._last_pct = 0
        self.vid_gen_btn.configure(state="disabled", text="🚀 Rendering…")
        self.vid_prev_btn.configure(state="disabled")
        self.vid_modify_btn.configure(state="disabled")
        self.download_btn.configure(state="disabled")
        self.result_text.configure(text="")
        self.download_btn.pack_forget()
        self.prev_label.configure(image="", text="")
        self.vid_pct_label.pack(fill="x", padx=16, pady=(10, 0))
        self.vid_progress.pack(fill="x", padx=16, pady=(4, 4))
        self.vid_status.pack(fill="x", padx=16, pady=(0, 4))
        self.vid_eta.pack(fill="x", padx=16, pady=(0, 10))
        self.vid_cancel_btn.pack(side="left", padx=(0, 8), before=self.vid_gen_btn)
        self.vid_progress["value"] = 0
        self.vid_pct_label.configure(text="0%")
        self.vid_status.configure(text=label, fg=C_GOLD)
        self.vid_eta.configure(text="⏳ Time left: calculating…")
        self._refresh_video_scroll()

    def _end_generation(self):
        self.is_generating = False
        self.vid_gen_btn.configure(state="normal", text="🚀 Generate Video")
        self.vid_prev_btn.configure(state="normal")
        self.vid_modify_btn.configure(state="normal")
        self.download_btn.configure(state="normal")
        self.vid_cancel_btn.pack_forget()
        self.vid_progress.pack_forget()
        self.vid_status.pack_forget()
        self.vid_eta.pack_forget()
        self.vid_pct_label.pack_forget()

    def _video_progress_update(self, pct, status):
        self._last_pct = max(0, min(100, int(pct)))
        self.vid_progress["value"] = self._last_pct
        self.vid_pct_label.configure(text=f"{self._last_pct}%")
        self.vid_status.configure(text=status, fg=C_DIM)

    def _video_eta_update(self, secs, start_time):
        if secs > 0:
            mins = int(secs // 60)
            rem = int(secs % 60)
            self.vid_eta.configure(
                text=f"⏳ Time left: {mins}m {rem}s  •  {self._last_pct}% complete")

    def _video_cancel(self):
        try:
            self.video_engine.cancel()
            self.vid_status.configure(text="⏹ Cancel request bheji gayi…")
        except Exception:
            pass

    def _video_done(self, result):
        self._end_generation()
        if result.get("success"):
            self.video_result = result
            vp = result["video_path"]
            size_mb = result.get("file_size", 0) / (1024 * 1024)
            dur = result.get("duration", 0)
            fps = result.get("fps", 0)
            res = result.get("resolution", "")
            extra = ""
            if result.get("is_modification"):
                extra = f"\n✏️ Modified from: {os.path.basename(str(result.get('original_video','')))}"

            self.result_text.configure(
                text=(f"✅ Video taiyar!\n"
                      f"📁 File: {os.path.basename(vp)}\n"
                      f"⏱ Duration: {dur}s  |  📐 {res}  |  ⚡ {fps} FPS\n"
                      f"💾 Size: {size_mb:.1f} MB  |  ⏱ Generation: "
                      f"{result.get('generation_time', 0):.1f}s\n"
                      f"🔊 Voice: {'Included' if result.get('voice_path') else 'None'}"
                      f"{extra}"),
                fg=C_ACCENT)
            self.result_card.pack(fill="x", padx=16, pady=8)
            self.download_btn.pack(side="left", padx=(0, 8))
            self.modify_card.pack(fill="x", padx=16, pady=8)

            prev = result.get("preview_path")
            if prev and os.path.exists(prev):
                try:
                    import PIL.Image
                    import PIL.ImageTk
                    im = PIL.Image.open(prev)
                    im.thumbnail((720, 405))
                    self._prev_img = PIL.ImageTk.PhotoImage(im)
                    self.prev_label.configure(image=self._prev_img, text="")
                except Exception:
                    self.prev_label.configure(text="Preview image ready")
            else:
                self.prev_label.configure(text="Preview ready")

            self._set_status(f"Video ready: {os.path.basename(vp)}")
        else:
            self.result_card.pack(fill="x", padx=16, pady=8)
            self.result_text.configure(
                text=f"❌ Fail: {result.get('error', 'Unknown error')}",
                fg=C_DANGER)
            self._set_status("Video generation failed")
        self._refresh_video_scroll()

    def _video_fail(self, err):
        self._end_generation()
        self.result_card.pack(fill="x", padx=16, pady=8)
        self.result_text.configure(text=f"❌ Video generation failed:\n{err}",
                                   fg=C_DANGER)
        self._set_status("Video generation failed")
        self._refresh_video_scroll()

    def _video_play(self):
        if self.video_result:
            vp = self.video_result.get("video_path")
            if vp and os.path.exists(vp):
                if not _open_path(vp):
                    messagebox.showinfo("Video", f"File ready:\n{vp}")

    def _video_download(self):
        """MP4 ko safe tareeqe se save karo (same-file / partial copy safe)."""
        if not self.video_result:
            return
        vp = self.video_result.get("video_path")
        if not (vp and os.path.isfile(vp)):
            messagebox.showerror("Error", "Video file nahi mili.")
            return

        # Sirf valid MP4 hi download karo (size + ftyp header)
        try:
            if os.path.getsize(vp) < 1024:
                messagebox.showerror(
                    "Error", "Video file bahut chhoti/khali hai. Dobara generate karein.")
                return
            with open(vp, "rb") as f:
                head = f.read(16)
            if b"ftyp" not in head:
                messagebox.showerror(
                    "Error", "Ye valid MP4 file nahi lagti. Dobara generate karein.")
                return
        except Exception as e:
            messagebox.showerror("Error", f"Video check failed: {e}")
            return

        try:
            default_name = os.path.basename(vp)
            if not default_name.lower().endswith(".mp4"):
                default_name += ".mp4"
            dest = filedialog.asksaveasfilename(
                title="Video Save Karein",
                defaultextension=".mp4",
                initialfile=default_name,
                filetypes=[("MP4 Video", "*.mp4"), ("All files", "*.*")])
            if not dest:
                return
            if not dest.lower().endswith(".mp4"):
                dest += ".mp4"

            src = os.path.abspath(vp)
            dst = os.path.abspath(dest)
            if os.path.normcase(src) == os.path.normcase(dst):
                self._set_status(f"Video already saved: {dst}")
                messagebox.showinfo("Download", f"Video pehle se yahan hai:\n{dst}")
                return

            # Temp copy + os.replace = partial file kabhi nahi banti
            tmp = dst + ".part"
            try:
                shutil.copy2(src, tmp)
                if os.path.getsize(tmp) != os.path.getsize(src):
                    raise IOError("copy size mismatch")
                os.replace(tmp, dst)
            finally:
                try:
                    if os.path.exists(tmp):
                        os.remove(tmp)
                except Exception:
                    pass

            # Sidecar JSON (metadata) — optional
            side = os.path.splitext(src)[0] + ".json"
            if os.path.exists(side):
                try:
                    shutil.copy2(side, os.path.splitext(dst)[0] + ".json")
                except Exception:
                    pass

            self._set_status(f"Saved: {dst}")
            if messagebox.askyesno(
                    "Download", f"Video save ho gayi:\n{dst}\n\nAb open karein?"):
                _open_path(dst)
        except Exception as e:
            messagebox.showerror("Download failed", str(e))

    # ── Video: Modify ─────────────────────────────────────────────
    def _video_modify(self):
        if self.is_generating:
            messagebox.showwarning("Busy", "Pehle wali render mukammal hone dein.")
            return
        if not self.video_result:
            messagebox.showwarning("Pehli video", "Pehle koi video generate karein.")
            return
        change = self.modify_prompt.get("1.0", "end-1c").strip()
        if not change:
            messagebox.showwarning("Change prompt", "Likhne: kya change karna hai?")
            return

        vp = self.video_result.get("video_path")
        if not (vp and os.path.exists(vp)):
            messagebox.showerror("Error", "Original video file nahi mili.")
            return
        original_prompt = (self.video_result.get("ai_specs", {}) or {}).get(
            "custom_prompt") or self.vid_prompt.get("1.0", "end-1c").strip()

        self._begin_generation("🧠 Change prompt samajh raha hai…")

        def work():
            try:
                result = self.video_engine.modify_video(
                    vp, change, original_prompt=original_prompt,
                    progress_callback=lambda p, s: self.after(
                        0, lambda: self._video_progress_update(p, s)))
                self._post_ui( lambda r=result: self._video_done(r))
            except Exception as e:
                self._post_ui( lambda e=e: self._video_fail(str(e)))

        threading.Thread(target=work, daemon=True).start()

    def _video_open_folder(self):
        folder = os.path.join(ROOT, "output", "videos")
        os.makedirs(folder, exist_ok=True)
        _open_path(folder)

    def _parse_res(self, res_str: str):
        parts = str(res_str).lower().split("x")
        try:
            return max(2, int(parts[0])), max(2, int(parts[1]))
        except Exception:
            return 1920, 1080

    # ═════════════════════════════════════════════════════════════════
    # LINKING PAGE
    # ═════════════════════════════════════════════════════════════════

    def _build_link_page(self):
        f = self.pages["link"].inner

        card = tk.Frame(f, bg=C_CARD, relief="ridge", bd=1)
        card.pack(fill="both", expand=True, padx=24, pady=24)

        tk.Label(card, text="🔗 Local Digital Brain Linking", font=F_H1,
                 bg=C_CARD, fg=C_ACCENT).pack(anchor="w", padx=20, pady=(18, 4))
        tk.Label(card,
                 text="100% local Digital Brain linking — koi doosra computer, "
                      "drive, UNC ya network nahi. Poora Digital Brain isi app "
                      "folder ke andar hai aur har launch par khud auto-connect "
                      "hota hai. Internet band ho tab bhi 100% kaam karta hai.",
                 font=F_FONT, bg=C_CARD, fg=C_TEXT, wraplength=880,
                 justify="left").pack(anchor="w", padx=20, pady=(0, 10))

        # Status display
        self.link_status_text = tk.Text(card, height=11, font=F_MONO,
                                        bg=C_CARD2, fg=C_TEXT, relief="flat",
                                        padx=12, pady=10, wrap="word")
        self.link_status_text.pack(fill="both", expand=True, padx=20, pady=(4, 12))

        # Buttons
        btn_frame = tk.Frame(card, bg=C_CARD)
        btn_frame.pack(fill="x", padx=20, pady=(0, 8))
        tk.Button(btn_frame, text="🔄 Refresh Digital Brain", font=F_BOLD,
                  bg=C_ACCENT, fg="white", relief="flat", cursor="hand2",
                  command=self._refresh_digital_brain).pack(side="left", padx=(0, 8), ipady=6)
        tk.Button(btn_frame, text="🔍 Search Digital Brain", font=F_BOLD,
                  bg=C_GOLD, fg="white", relief="flat", cursor="hand2",
                  command=self._search_digital_brain).pack(side="left", padx=(0, 8), ipady=6)
        tk.Button(btn_frame, text="📊 View Status", font=F_BOLD,
                  bg=C_CARD2, fg=C_TEXT, relief="flat", cursor="hand2",
                  command=self._show_digital_brain_status).pack(side="left", ipady=6)

        row2 = tk.Frame(card, bg=C_CARD)
        row2.pack(fill="x", padx=20, pady=(0, 16))
        tk.Button(row2, text="💾 Export Links", font=F_SMALL,
                  bg=C_CARD2, fg=C_TEXT, relief="flat",
                  command=self._export_digital_brain_links).pack(side="left", padx=(0, 6), ipady=4)
        tk.Button(row2, text="📥 Import Links", font=F_SMALL,
                  bg=C_CARD2, fg=C_TEXT, relief="flat",
                  command=self._import_digital_brain_links).pack(side="left", padx=(0, 6), ipady=4)
        tk.Button(row2, text="🗑️ Clear Cache", font=F_SMALL,
                  bg=C_DANGER, fg="white", relief="flat", cursor="hand2",
                  command=self._clear_digital_brain_cache).pack(side="left", ipady=4)

    def _refresh_digital_brain(self):
        """Refresh local Digital Brain content."""
        try:
            from linking_system import get_digital_brain_status
            status = get_digital_brain_status()
            
            status_text = f"""📊 Digital Brain Status
=====================
✅ Available: {status['available']}
📁 Location: {status['path']}
📄 Total files: {status['total_files']}
💾 Size: {status['total_size_mb']} MB
📂 Categories: {status['categories']}

Available categories:
"""
            for category in status['categories_list']:
                status_text += f"• {category}\n"
            
            self.link_status_text.delete("1.0", "end")
            self.link_status_text.insert("1.0", status_text)
            
            self._set_status("Digital Brain refreshed")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to refresh Digital Brain: {e}")
            self._set_status("Digital Brain refresh failed")

    def _search_digital_brain(self):
        """Search through Digital Brain content."""
        search_query = simpledialog.askstring("Search Digital Brain", 
                                            "Enter search term:")
        if not search_query:
            return
        
        try:
            from linking_system import search_digital_brain
            results = search_digital_brain(search_query)
            
            search_text = f"🔍 Search Results for '{search_query}'\n"
            search_text += "=" * 50 + "\n\n"
            
            if not results:
                search_text += "No results found."
            else:
                for i, result in enumerate(results[:10]):  # Show top 10
                    search_text += f"{i+1}. {result['path']}\n"
                    search_text += f"   {result['snippet'][:100]}...\n\n"
            
            self.link_status_text.delete("1.0", "end")
            self.link_status_text.insert("1.0", search_text)
            
            self._set_status(f"Found {len(results)} results")
        except Exception as e:
            messagebox.showerror("Error", f"Search failed: {e}")
            self._set_status("Search failed")

    def _show_digital_brain_status(self):
        """Show detailed Digital Brain status."""
        try:
            from linking_system import get_digital_brain_status, get_digital_brain_categories
            status = get_digital_brain_status()
            categories = get_digital_brain_categories()
            
            status_text = f"""📊 Digital Brain Status
=====================
✅ Available: {status['available']}
📁 Location: {status['path']}
📄 Total files: {status['total_files']}
💾 Size: {status['total_size_mb']} MB
📂 Categories: {status['categories']}

Category Details:
"""
            for category, data in categories.items():
                status_text += f"\n• {category}: {data['count']} items\n"
                for link in data.get('links', [])[:3]:  # Show first 3 links
                    target = link.get('target', 'N/A')
                    status_text += f"  - {target}\n"
            
            self.link_status_text.delete("1.0", "end")
            self.link_status_text.insert("1.0", status_text)
            
            self._set_status("Status displayed")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to show status: {e}")
            self._set_status("Status display failed")

    def _export_digital_brain_links(self):
        """Export Digital Brain links."""
        try:
            from linking_system import get_digital_brain_categories
            categories = get_digital_brain_categories()
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                title="Export Digital Brain Links"
            )
            
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(categories, f, indent=2, ensure_ascii=False)
                
                messagebox.showinfo("Success", f"Links exported to {filename}")
                self._set_status("Links exported")
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {e}")
            self._set_status("Export failed")

    def _import_digital_brain_links(self):
        """Import Digital Brain links."""
        try:
            filename = filedialog.askopenfilename(
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                title="Import Digital Brain Links"
            )
            
            if filename:
                with open(filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Save to file_links directory (EXE-safe ROOT)
                file_links_dir = os.path.join(ROOT, "core", "file_links")
                os.makedirs(file_links_dir, exist_ok=True)
                config_file = os.path.join(file_links_dir, "imported_config.json")
                
                with open(config_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                
                messagebox.showinfo("Success", f"Links imported from {filename}")
                self._set_status("Links imported")
        except Exception as e:
            messagebox.showerror("Error", f"Import failed: {e}")
            self._set_status("Import failed")

    def _clear_digital_brain_cache(self):
        """Clear local Digital Brain cache (EXE-safe ROOT path)."""
        if not messagebox.askyesno(
                "Confirm",
                "Clear local Digital Brain cache?\n\n"
                "This deletes the local copy but it can be regenerated "
                "when needed. Aap ka original data delete NAHI hota."):
            return

        try:
            # Sirf cache/temp delete karo — asli local Digital Brain files
            # (knowledge/, digitalbrain/, model/, data/) kabhi delete nahi.
            cache_files = [
                os.path.join(ROOT, "core", "file_links",
                             "brain_status_cache.json"),
                os.path.join(ROOT, "core", "file_links",
                             "brain_status_cache.json.tmp"),
                os.path.join(ROOT, "digitalbrain", ".cache"),
            ]
            removed = 0
            for path in cache_files:
                try:
                    if os.path.isdir(path):
                        shutil.rmtree(path, ignore_errors=True)
                        removed += 1
                    elif os.path.exists(path):
                        os.remove(path)
                        removed += 1
                except Exception:
                    pass
            messagebox.showinfo(
                "Success",
                f"Cache cleared ({removed} item).\n\n"
                "Local Digital Brain files safe hain — sirf index cache "
                "delete hua hai.")
            self._set_status("Cache cleared — Digital Brain safe")
            self._refresh_link_status()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to clear cache: {e}")
            self._set_status("Cache clear failed")

    def _refresh_link_status(self):
        """Safe status refresh — local Digital Brain only.

        Purani network/junction wali linking ab use nahi hoti, is liye ye
        method kabhi bhi missing widget ya external path par crash nahi karta.
        """
        try:
            self._refresh_digital_brain()
        except Exception as e:
            try:
                self.link_status_text.delete("1.0", "end")
                self.link_status_text.insert("1.0", f"Error: {e}")
            except Exception:
                pass
            self._set_status("Digital Brain status error")

    # ═════════════════════════════════════════════════════════════════
    # API PAGE (local API key — 100% local accounts)
    # ═════════════════════════════════════════════════════════════════

    def _build_api_page(self):
        f = self.pages["api"].inner
        self._api_key = ""

        card = tk.Frame(f, bg=C_CARD, relief="ridge", bd=1)
        card.pack(fill="both", expand=True, padx=24, pady=18)

        tk.Label(card, text="🌐 Hemomemo API — Apni Key Lein", font=F_H1,
                 bg=C_CARD, fg=C_ACCENT).pack(anchor="w", padx=20, pady=(14, 2))
        tk.Label(card,
                 text="Ye API sirf isi PC par chalti hai (127.0.0.1) — koi "
                      "platform/cloud API nahi. Apna email + password se local "
                      "account banayein; aap ki apni hemo… key milti hai.",
                 font=F_FONT, bg=C_CARD, fg=C_TEXT, wraplength=900,
                 justify="left").pack(anchor="w", padx=20, pady=(0, 6))
        self.api_server_label = tk.Label(
            card, text="API: starting…", font=F_SMALL, bg=C_CARD, fg=C_DIM)
        self.api_server_label.pack(anchor="w", padx=20, pady=(0, 8))

        srvbtns = tk.Frame(card, bg=C_CARD)
        srvbtns.pack(fill="x", padx=20, pady=(0, 8))
        self.api_server_toggle_btn = tk.Button(
            srvbtns, text="🟢 Server ON", font=F_BOLD, bg=C_SUCCESS,
            fg="white", relief="flat", cursor="hand2",
            command=self._toggle_api_server, padx=18, pady=6)
        self.api_server_toggle_btn.pack(side="left", padx=(0, 8))
        tk.Button(srvbtns, text="🔄 Refresh Status", font=F_SMALL,
                  bg=C_CARD2, fg=C_TEXT, relief="flat", cursor="hand2",
                  command=self._refresh_server_status, padx=10, pady=5).pack(
                      side="left")
        tk.Label(card,
                 text="Ek hi button: Server ON/OFF. Server OFF karne se sirf "
                      "local API/website band hoti hai — chat, coding aur video "
                      "generation chalti rehti hai.",
                 font=F_SMALL, bg=C_CARD, fg=C_DIM, wraplength=900,
                 justify="left").pack(anchor="w", padx=20, pady=(0, 6))

        # 🎛️ GENERATION QUALITY: Temperature / Top-P (manual control)
        #    Default = app ki best setting; user apni marzi se badal sakta hai.
        gen = tk.LabelFrame(
            card, text=" 🎛️ Generation Quality — Temperature / Top-P ",
            font=F_BOLD, bg=C_CARD, fg=C_GOLD, bd=1, relief="ridge")
        gen.pack(fill="x", padx=20, pady=(0, 8))
        self._sampling_ready = False
        temprow = tk.Frame(gen, bg=C_CARD)
        temprow.pack(fill="x", padx=10, pady=(6, 0))
        tk.Label(temprow, text="Temperature:", font=F_SMALL, bg=C_CARD,
                 fg=C_TEXT).pack(side="left")
        self.api_temp_scale = tk.Scale(
            temprow, from_=0.05, to=1.50, resolution=0.05,
            orient="horizontal", length=270, bg=C_CARD, fg=C_TEXT,
            troughcolor=C_CARD2, highlightthickness=0, showvalue=False,
            command=lambda _v: self._api_sampling_changed())
        self.api_temp_scale.pack(side="left", padx=(8, 6))
        self.api_temp_val = tk.Label(temprow, text="0.50", font=F_BOLD,
                                     bg=C_CARD, fg=C_ACCENT, width=5,
                                     anchor="w")
        self.api_temp_val.pack(side="left")
        tk.Label(temprow, text="(kam = serious/sahi, zyada = creative)",
                 font=F_SMALL, bg=C_CARD, fg=C_DIM).pack(side="left", padx=6)
        toprow = tk.Frame(gen, bg=C_CARD)
        toprow.pack(fill="x", padx=10, pady=(0, 2))
        tk.Label(toprow, text="Top-P (nucleus):", font=F_SMALL, bg=C_CARD,
                 fg=C_TEXT).pack(side="left")
        self.api_top_scale = tk.Scale(
            toprow, from_=0.05, to=1.00, resolution=0.05,
            orient="horizontal", length=270, bg=C_CARD, fg=C_TEXT,
            troughcolor=C_CARD2, highlightthickness=0, showvalue=False,
            command=lambda _v: self._api_sampling_changed())
        self.api_top_scale.pack(side="left", padx=(8, 6))
        self.api_top_val = tk.Label(toprow, text="0.90", font=F_BOLD,
                                    bg=C_CARD, fg=C_ACCENT, width=5,
                                    anchor="w")
        self.api_top_val.pack(side="left")
        tk.Label(toprow, text="(0.90 = best quality; kam = safe/short)",
                 font=F_SMALL, bg=C_CARD, fg=C_DIM).pack(side="left", padx=6)
        genbtns = tk.Frame(gen, bg=C_CARD)
        genbtns.pack(fill="x", padx=10, pady=(0, 6))
        self.api_temp_scale.bind("<ButtonRelease-1>",
                                 lambda _e: self._api_sampling_save())
        self.api_top_scale.bind("<ButtonRelease-1>",
                                lambda _e: self._api_sampling_save())
        tk.Button(genbtns, text="✔ Apply", font=F_SMALL, bg=C_ACCENT,
                  fg="white", relief="flat", cursor="hand2",
                  command=self._api_sampling_save, padx=10, pady=3).pack(
                      side="left", padx=(0, 6))
        tk.Button(genbtns, text="↺ Best Default", font=F_SMALL, bg=C_CARD2,
                  fg=C_TEXT, relief="flat", cursor="hand2",
                  command=self._api_sampling_reset, padx=10, pady=3).pack(
                      side="left", padx=(0, 6))
        self.api_sampling_status = tk.Label(
            genbtns, text="Default: Temp 0.50 · Top-P 0.90 (best)",
            font=F_SMALL, bg=C_CARD, fg=C_DIM)
        self.api_sampling_status.pack(side="left", padx=8)

        form = tk.Frame(card, bg=C_CARD)
        form.pack(fill="x", padx=20, pady=(0, 6))
        tk.Label(form, text="Email:", font=F_BOLD, bg=C_CARD,
                 fg=C_TEXT).grid(row=0, column=0, sticky="w", pady=4)
        self.api_email = tk.Entry(form, font=F_FONT, bg=C_CARD2, fg=C_TEXT,
                                  relief="flat")
        self.api_email.grid(row=0, column=1, sticky="ew", padx=(8, 0), pady=4,
                            ipady=5)
        tk.Label(form, text="Password:", font=F_BOLD, bg=C_CARD,
                 fg=C_TEXT).grid(row=1, column=0, sticky="w", pady=4)
        self.api_pass = tk.Entry(form, font=F_FONT, bg=C_CARD2, fg=C_TEXT,
                                 relief="flat", show="•")
        self.api_pass.grid(row=1, column=1, sticky="ew", padx=(8, 0), pady=4,
                           ipady=5)
        form.columnconfigure(1, weight=1)

        btns = tk.Frame(card, bg=C_CARD)
        btns.pack(fill="x", padx=20, pady=(4, 6))
        tk.Button(btns, text="🆕 Nayi API lein (Sign-up)", font=F_BOLD,
                  bg=C_ACCENT, fg="white", relief="flat", cursor="hand2",
                  command=self._api_signup).pack(side="left", padx=(0, 8),
                                                 ipady=6)
        tk.Button(btns, text="👤 Sign-in", font=F_BOLD, bg=C_GOLD, fg="white",
                  relief="flat", cursor="hand2",
                  command=self._api_signin).pack(side="left", padx=(0, 8),
                                                 ipady=6)

        self.api_status = tk.Label(card, text="", font=F_SMALL, bg=C_CARD,
                                   fg=C_DIM, anchor="w")
        self.api_status.pack(fill="x", padx=20, pady=(0, 4))

        tk.Label(card, text="🔑 Aap ki API key(s) — copy kar ke use karein:",
                 font=F_BOLD, bg=C_CARD, fg=C_TEXT).pack(
                     anchor="w", padx=20, pady=(6, 2))
        self.api_key_text = tk.Text(card, height=3, font=F_MONO, bg=C_CARD2,
                                    fg=C_TEXT, relief="flat", padx=10, pady=6,
                                    wrap="none")
        self.api_key_text.pack(fill="x", padx=20, pady=(0, 4))
        self.api_key_text.configure(state="disabled")

        keybtns = tk.Frame(card, bg=C_CARD)
        keybtns.pack(fill="x", padx=20, pady=(0, 8))
        tk.Button(keybtns, text="📋 Key Copy", font=F_SMALL, bg=C_CARD2,
                  fg=C_TEXT, relief="flat",
                  command=self._api_copy_key).pack(side="left", padx=(0, 6),
                                                   ipady=4)
        tk.Button(keybtns, text="➕ Nayi Key (max 3)", font=F_SMALL,
                  bg=C_CARD2, fg=C_TEXT, relief="flat",
                  command=self._api_new_key).pack(side="left", padx=(0, 6),
                                                  ipady=4)
        tk.Button(keybtns, text="📊 Meri Usage", font=F_SMALL, bg=C_CARD2,
                  fg=C_TEXT, relief="flat",
                  command=self._api_show_me).pack(side="left", ipady=4)
        self.api_me_label = tk.Label(card, text="", font=F_SMALL, bg=C_CARD,
                                     fg=C_DIM, anchor="w")
        self.api_me_label.pack(fill="x", padx=20, pady=(0, 6))

        docs = tk.Text(card, height=5, font=F_MONO, bg=C_CARD2, fg=C_TEXT,
                       relief="flat", padx=12, pady=8, wrap="word")
        docs.pack(fill="both", expand=True, padx=20, pady=(0, 16))
        docs.insert("1.0", (
            "Local API endpoints (sirf is PC par):\n"
            "  GET  http://127.0.0.1:8790/health\n"
            "  GET  http://127.0.0.1:8790/v1/info\n"
            "  POST http://127.0.0.1:8790/v1/chat\n"
            "Headers: X-Hemomemo-Key: <aap ki hemo… key>  |  "
            "X-Hemomemo-Ts: <unix-sec>  |  X-Hemomemo-Nonce: <new-each-request>\n"
            "Body:    {\"prompt\": \"aap ka sawal\", \"temperature\": 0.5, "
            "\"top_p\": 0.9}\n"
            "         (temperature/top_p optional — upar ke sliders ki "
            "saved default bhi chalti hai)\n\n"
            "100% local: koi OpenAI/Gemini/cloud nahi. Key sirf isi PC ke "
            "data\\hemomemo_users.json me (PBKDF2-hashed password) rehti hai."))
        docs.configure(state="disabled")

    def _refresh_api(self):
        try:
            self.api_server_label.configure(text=self.server_var.get())
        except Exception:
            pass
        # 🎛️ saved Temperature/Top-P scales par dikhao
        try:
            from model.sampling_config import load as _sc_load
            cfg = _sc_load()
            self._sampling_ready = False
            self.api_temp_scale.set(cfg["temperature"])
            self.api_top_scale.set(cfg["top_p"])
            self.api_temp_val.configure(text="%.2f" % cfg["temperature"])
            self.api_top_val.configure(text="%.2f" % cfg["top_p"])
            self.api_sampling_status.configure(
                text="Current: Temp %.2f · Top-P %.2f (best default: 0.50/0.90)"
                % (cfg["temperature"], cfg["top_p"]))
            self._sampling_ready = True
        except Exception:
            try:
                self._sampling_ready = True
            except Exception:
                pass

    def _api_sampling_changed(self):
        """Slider hilte waqt sirf value-label update — save release par."""
        if not getattr(self, "_sampling_ready", False):
            return
        try:
            self.api_temp_val.configure(
                text="%.2f" % float(self.api_temp_scale.get()))
            self.api_top_val.configure(
                text="%.2f" % float(self.api_top_scale.get()))
        except Exception:
            pass

    def _api_sampling_save(self):
        """Temperature/Top-P ko data/generation_settings.json me save karo."""
        try:
            from model.sampling_config import save as _sc_save
            cfg = _sc_save(float(self.api_temp_scale.get()),
                           float(self.api_top_scale.get()))
            self.api_temp_val.configure(text="%.2f" % cfg["temperature"])
            self.api_top_val.configure(text="%.2f" % cfg["top_p"])
            self.api_sampling_status.configure(
                text="✔ Saved: Temp %.2f · Top-P %.2f (chat + API par lagoo)"
                % (cfg["temperature"], cfg["top_p"]))
            self._set_status("Generation settings saved")
        except Exception as e:
            try:
                self.api_sampling_status.configure(
                    text="Save fail: %s" % str(e)[:80])
            except Exception:
                pass

    def _api_sampling_reset(self):
        """Best default (Temp 0.50 / Top-P 0.90) par wapas."""
        try:
            from model.sampling_config import reset as _sc_reset
            cfg = _sc_reset()
            self._sampling_ready = False
            self.api_temp_scale.set(cfg["temperature"])
            self.api_top_scale.set(cfg["top_p"])
            self.api_temp_val.configure(text="%.2f" % cfg["temperature"])
            self.api_top_val.configure(text="%.2f" % cfg["top_p"])
            self._sampling_ready = True
            self.api_sampling_status.configure(
                text="↺ Best default lagoo: Temp %.2f · Top-P %.2f"
                % (cfg["temperature"], cfg["top_p"]))
            self._set_status("Best default generation settings restored")
        except Exception as e:
            try:
                self.api_sampling_status.configure(
                    text="Reset fail: %s" % str(e)[:80])
            except Exception:
                pass

    def _api_credentials(self):
        return (self.api_email.get().strip(),
                self.api_pass.get())

    def _api_apply(self, res: dict):
        if not isinstance(res, dict):
            res = {"error": "unknown response"}
        if res.get("ok"):
            self._api_key = str(res.get("key") or "")
            keys = res.get("keys") or ([self._api_key] if self._api_key else [])
            self.api_key_text.configure(state="normal")
            self.api_key_text.delete("1.0", "end")
            self.api_key_text.insert("1.0", "\n".join(str(k) for k in keys))
            self.api_key_text.configure(state="disabled")
            email = res.get("email", "")
            self.api_status.configure(
                text=f"✅ {email} — API key ready. Neeche se copy karein.",
                fg=C_ACCENT)
            self._set_status("API key ready — copy kar lein")
        else:
            self.api_status.configure(
                text=f"❌ {res.get('error', 'failed')}", fg=C_DANGER)

    def _api_signup(self):
        email, password = self._api_credentials()
        try:
            from server import accounts
            self._api_apply(accounts.signup(email, password))
        except Exception as e:
            self.api_status.configure(text=f"❌ {e}", fg=C_DANGER)

    def _api_signin(self):
        email, password = self._api_credentials()
        try:
            from server import accounts
            self._api_apply(accounts.signin(email, password))
        except Exception as e:
            self.api_status.configure(text=f"❌ {e}", fg=C_DANGER)

    def _api_new_key(self):
        if not self._api_key:
            messagebox.showwarning("API key", "Pehle sign-up ya sign-in karein.")
            return
        try:
            from server import accounts
            self._api_apply(accounts.new_key(self._api_key))
        except Exception as e:
            self.api_status.configure(text=f"❌ {e}", fg=C_DANGER)

    def _api_copy_key(self):
        try:
            if not self._api_key:
                messagebox.showwarning("API key", "Pehle key lein.")
                return
            self.clipboard_clear()
            self.clipboard_append(self._api_key)
            self._set_status("API key clipboard me copy ho gayi ✅")
            self.api_status.configure(
                text="📋 Key copy ho gayi — X-Hemomemo-Key header me lagayein.",
                fg=C_ACCENT)
        except Exception as e:
            self.api_status.configure(text=f"❌ copy: {e}", fg=C_DANGER)

    def _api_show_me(self):
        if not self._api_key:
            messagebox.showwarning("API key", "Pehle key lein.")
            return
        try:
            from server import accounts
            me = accounts.me(self._api_key) or {}
            self.api_me_label.configure(
                text=(f"Email: {me.get('email', '—')}  |  "
                      f"Requests: {me.get('requests', 0)}  |  "
                      f"Created: {me.get('created', '—')}  |  "
                      f"Keys: {len(me.get('keys') or [])}"))
        except Exception as e:
            self.api_me_label.configure(text=f"❌ {e}")

    # ═════════════════════════════════════════════════════════════════
    # QANOON PAGE (compliance — video system included)
    # ═════════════════════════════════════════════════════════════════

    def _build_qanoon_page(self):
        f = self.pages["qanoon"].inner

        card = tk.Frame(f, bg=C_CARD, relief="ridge", bd=1)
        card.pack(fill="both", expand=True, padx=24, pady=24)

        tk.Label(card, text="☪ QANOON — Compliance & System", font=F_H1,
                 bg=C_CARD, fg=C_GOLD).pack(anchor="w", padx=20, pady=(18, 4))
        tk.Label(card,
                 text="Video system QANOON ka hissa hai: 100% local rendering, "
                      "local ffmpeg, local AI voice — koi cloud model ya AI "
                      "platform API nahi.",
                 font=F_FONT, bg=C_CARD, fg=C_TEXT, wraplength=880,
                 justify="left").pack(anchor="w", padx=20, pady=(0, 10))

        self.qanoon_text = tk.Text(card, height=18, font=F_MONO,
                                   bg=C_CARD2, fg=C_TEXT, relief="flat",
                                   padx=14, pady=12, wrap="word")
        self.qanoon_text.pack(fill="both", expand=True, padx=20, pady=(0, 8))

        owner_row = tk.Frame(card, bg=C_CARD)
        owner_row.pack(fill="x", padx=20, pady=(0, 16))
        tk.Button(owner_row, text="Owner Control", font=F_SMALL,
                  bg=C_GOLD, fg="white", relief="flat", cursor="hand2",
                  command=self._owner_control).pack(side="left")
        tk.Button(owner_row, text="Verify Integrity", font=F_SMALL,
                  bg=C_CARD2, fg=C_TEXT, relief="flat", cursor="hand2",
                  command=self._owner_verify).pack(side="left", padx=6)
        tk.Button(owner_row, text="Owner Certificate", font=F_SMALL,
                  bg=C_CARD2, fg=C_TEXT, relief="flat", cursor="hand2",
                  command=self._owner_export_cert).pack(side="left")
        self.owner_status_label = tk.Label(
            owner_row, text="OWNER: HMHS", font=F_SMALL,
            bg=C_CARD, fg=C_GOLD)
        self.owner_status_label.pack(side="right")

    def _refresh_qanoon(self):
        try:
            _ost = {}
            if owner_guard is not None:
                try:
                    _ost = owner_guard.status()
                except Exception:
                    _ost = {}
            _integ = _ost.get("integrity") or {}
            lines = [
                "QANOON-1  LOCAL ONLY",
                "  • Chat: local NumPy dimagh — koi LLM/cloud API nahi.",
                "  • Video: procedural renderer + local ffmpeg (libx264).",
                "  • Voice: local Windows SAPI5 TTS (pyttsx3 / PowerShell).",
                "  • Koi data bahar nahi jata. Koi platform/AI API key nahi.",
                "  • Local API key (hemo…) sirf isi PC par — API page se lein.",
                "",
                "QANOON-2  VIDEO SYSTEM (compliance-approved)",
                "  • Video types library: %s" % self._safe_lib_line(),
                "  • Motion effects: 624 (22 categories, qualified intensity)",
                "  • Max duration: 300 sec (5 min) | 720p → 4K | 24–60 fps",
                "  • MP4 H.264 + AAC voice/music | direct download",
                "  • Modify: maujooda video ko naye prompt se re-render",
                "",
                "QANOON-3  PROCESS CONTROL",
                "  • Linking sirf local digitalbrain folder se auto-connect.",
                "  • API server default OFF — sirf Server ON button se start.",
                "  • --silent-link mode: manual maintenance, koi window nahi.",
                "  • CREATE_NO_WINDOW for ffmpeg/subprocess calls.",
                "",
                "QANOON-4  LINKING & STANDALONE",
                "  • Digital Brain isi app folder ke andar local copy hai.",
                "  • Har launch par auto-connect — internet ki zaroorat nahi.",
                "  • Koi D:\\ / C:\\ / UNC / junction / doosra computer nahi.",
                "",
                "QANOON-5  OWNERSHIP & ANTI-REBRAND",
                "  • Owner: Hafiz Muhammed Huzaifa Shamim (HMHS)",
                "  • Fingerprint: %s" % (
                    _ost.get("fingerprint") or "HMHS-9865-76E6-8E7F"),
                "  • License: %s" % (
                    _ost.get("license") or
                    "HMHS Proprietary License (future versions); v5.2.0 and earlier MIT"),
                "  • Integrity: %s" % (
                    str(_integ.get("state", "unsealed")).upper()),
                "  • Official HMHS build: %s" % (
                    "YES" if _ost.get("official") else "NO / UNVERIFIED"),
                "  • Owner mode: %s" % (
                    "ON" if _ost.get("owner_unlocked") else "OFF"),
                "  • Video watermark: %s" % (
                    "ON" if _ost.get("watermark") else "OFF"),
                "  • Official site: https://hemomemo-ai.netlify.app",
                "  • Official repo: https://github.com/noity0/hemomemo-ai",
                "  • Owner key app/ZIP/repo me kabhi shamil nahi hoti.",
                "",
                "QANOON-6  SYSTEM",
                "  • App root: %s" % ROOT,
                "  • ffmpeg: %s" % (self.video_engine.ffmpeg or "NOT FOUND"),
                "  • ffmpeg exists: %s" % (
                    bool(self.video_engine.ffmpeg and
                         os.path.exists(self.video_engine.ffmpeg))),
                "  • Output: %s" % self.video_engine.output_dir,
                "  • API: %s" % self.server_var.get(),
                "  • Link: %s / %s" % (
                    self.connection.get_status().get("sync_status"),
                    self.connection.get_status().get("node_id")),
                "",
                "QANOON: 100% local, server OFF by default, no external AI.",
            ]
            self.qanoon_text.delete("1.0", "end")
            self.qanoon_text.insert("1.0", "\n".join(lines))
            if getattr(self, "owner_status_label", None) is not None:
                self.owner_status_label.configure(
                    text="OWNER: HMHS | %s" % (
                        str(_integ.get("state", "unsealed")).upper()),
                    fg=C_SUCCESS if _ost.get("official") else C_DANGER)
        except Exception as e:
            _log(f"qanoon: {e}")

    def _safe_lib_line(self) -> str:
        try:
            from video_types_library_v6 import library_stats
            st = library_stats()
            return (f"{st.get('video_types', 0)} types / "
                    f"{st.get('categories', 0)} categories / "
                    f"{st.get('motion_effects', 0)} effects")
        except Exception:
            return "874 types / 35 categories / 624 effects"

    # ═════════════════════════════════════════════════════════════════
    # OWNER CONTROL (HMHS only — key app/ZIP/repo me nahi hoti)
    # ═════════════════════════════════════════════════════════════════

    def _owner_status_snapshot(self) -> Dict[str, Any]:
        if owner_guard is None:
            return {"state": "unavailable", "official": False,
                    "message": "Ownership module load nahi hua."}
        try:
            return owner_guard.status()
        except Exception as e:
            return {"state": "error", "official": False,
                    "message": str(e)}

    def _owner_control(self):
        if owner_guard is None:
            messagebox.showerror("Owner Control",
                                 "Ownership module load nahi hua.")
            return
        win = tk.Toplevel(self)
        win.title("HMHS Owner Control")
        win.geometry("700x580")
        win.configure(bg=C_BG)
        win.transient(self)

        tk.Label(win, text="HMHS Owner Control", font=F_H1,
                 bg=C_BG, fg=C_GOLD).pack(anchor="w", padx=18, pady=(14, 4))
        tk.Label(win,
                 text="Owner key sirf aap ke paas hai. Iske baghair branding, "
                      "watermark aur re-seal control lock rehte hain. Key "
                      "app/ZIP/GitHub me kabhi shamil na karein.",
                 font=F_SMALL, bg=C_BG, fg=C_TEXT, wraplength=640,
                 justify="left").pack(anchor="w", padx=18, pady=(0, 8))

        info = tk.Text(win, height=15, font=F_MONO, bg=C_CARD2, fg=C_TEXT,
                       relief="flat", padx=12, pady=10, wrap="word")
        info.pack(fill="both", expand=True, padx=18, pady=(0, 10))

        btns = tk.Frame(win, bg=C_BG)
        btns.pack(fill="x", padx=18, pady=(0, 14))

        def refresh():
            st = self._owner_status_snapshot()
            integ = st.get("integrity") or {}
            lines = [
                "Owner: %s (%s)" % (
                    st.get("owner", "Hafiz Muhammed Huzaifa Shamim"),
                    st.get("owner_short", "HMHS")),
                "Fingerprint: %s" % st.get(
                    "fingerprint", "HMHS-9865-76E6-8E7F"),
                "License: %s" % st.get("license", "HMHS Proprietary"),
                "Integrity: %s" % str(
                    integ.get("state", st.get("state", "unsealed"))).upper(),
                "Seal valid: %s" % integ.get("seal_ok"),
                "EXE hash valid: %s" % integ.get("exe_ok"),
                "Attribution present: %s" % integ.get("attribution_ok"),
                "Owner mode: %s" % (
                    "ON" if st.get("owner_unlocked") else "OFF"),
                "Watermark: %s" % (
                    "ON" if st.get("watermark") else "OFF"),
                "Official site: %s" % st.get("official_site", ""),
                "Official repo: %s" % st.get("official_repo", ""),
                "",
                st.get("message") or integ.get("message") or "",
            ]
            info.delete("1.0", "end")
            info.insert("1.0", "\n".join(lines))
            unlock_btn.configure(
                text=("Lock Owner Mode" if st.get("owner_unlocked")
                      else "Unlock Owner Mode"))
            wm_btn.configure(
                text=("Watermark: ON" if st.get("watermark")
                      else "Watermark: OFF"))

        def do_unlock():
            if owner_guard.is_owner_unlocked():
                owner_guard.lock_owner()
                messagebox.showinfo("Owner Mode", "Owner mode OFF.",
                                    parent=win)
                refresh()
                self._refresh_qanoon()
                return
            key = simpledialog.askstring(
                "Owner Key", "HMHS owner key:", show="*", parent=win)
            if not key:
                return
            res = owner_guard.unlock_owner(key)
            messagebox.showinfo("Owner Mode", res.get("message", ""),
                                parent=win)
            refresh()
            self._refresh_qanoon()

        def do_watermark():
            if not owner_guard.is_owner_unlocked():
                messagebox.showwarning("Owner Mode",
                                       "Pehle owner mode unlock karein.",
                                       parent=win)
                return
            res = owner_guard.set_watermark(
                not owner_guard.watermark_enabled())
            messagebox.showinfo("Watermark", res.get("message", ""),
                                parent=win)
            refresh()
            self._refresh_qanoon()

        def do_reseal():
            if not owner_guard.is_owner_unlocked():
                messagebox.showwarning("Owner Mode",
                                       "Pehle owner mode unlock karein.",
                                       parent=win)
                return
            if not messagebox.askyesno(
                    "Re-seal Build",
                    "Naya integrity seal banayein?\n\n"
                    "Ye sirf official update ke baad karein. Build ke baad "
                    "EXE ka hash bhi seal me shamil hota hai.",
                    parent=win):
                return
            exe = sys.executable if FROZEN else None
            res = owner_guard.seal_manifest(exe_path=exe)
            if res.get("success"):
                msg = ("Seal ban gayi.\nFiles: %s\nEXE: %s"
                       % (res.get("files"),
                          res.get("exe_sha256") or "—"))
            else:
                msg = res.get("message", "Failed")
            messagebox.showinfo("Re-seal", msg, parent=win)
            refresh()
            self._refresh_qanoon()

        def do_cert():
            dest = filedialog.asksaveasfilename(
                title="Owner certificate save karein",
                defaultextension=".json",
                initialfile="HMHS-owner-certificate.json",
                filetypes=[("JSON", "*.json")], parent=win)
            if not dest:
                return
            path = owner_guard.export_certificate(dest)
            if path:
                messagebox.showinfo("Owner Certificate",
                                    "Save ho gaya:\n%s" % path, parent=win)
            else:
                messagebox.showerror("Owner Certificate", "Export fail.",
                                     parent=win)

        def do_rotate():
            if not owner_guard.is_owner_unlocked():
                messagebox.showwarning("Owner Mode",
                                       "Pehle owner mode unlock karein.",
                                       parent=win)
                return
            if not messagebox.askyesno(
                    "Rotate Owner Key",
                    "Naya owner key banayein? Purani key foran band ho "
                    "jayegi.", parent=win):
                return
            res = owner_guard.rotate_owner_key()
            if res.get("success"):
                messagebox.showinfo(
                    "New Owner Key",
                    "Naya key (abhi save karein, dobara nahi dikhega):\n\n%s"
                    % res.get("new_key", ""), parent=win)
            else:
                messagebox.showerror("Owner Key",
                                     res.get("message", "Failed"),
                                     parent=win)
            refresh()
            self._refresh_qanoon()

        unlock_btn = tk.Button(btns, text="Unlock Owner Mode", font=F_BOLD,
                               bg=C_GOLD, fg="white", relief="flat",
                               cursor="hand2", command=do_unlock)
        unlock_btn.pack(side="left")
        wm_btn = tk.Button(btns, text="Watermark: ON", font=F_SMALL,
                           bg=C_CARD2, fg=C_TEXT, relief="flat",
                           cursor="hand2", command=do_watermark)
        wm_btn.pack(side="left", padx=6)
        tk.Button(btns, text="Re-seal", font=F_SMALL, bg=C_CARD2,
                  fg=C_TEXT, relief="flat", cursor="hand2",
                  command=do_reseal).pack(side="left", padx=6)
        tk.Button(btns, text="Certificate", font=F_SMALL, bg=C_CARD2,
                  fg=C_TEXT, relief="flat", cursor="hand2",
                  command=do_cert).pack(side="left", padx=6)
        tk.Button(btns, text="Rotate Key", font=F_SMALL, bg=C_CARD2,
                  fg=C_TEXT, relief="flat", cursor="hand2",
                  command=do_rotate).pack(side="left", padx=6)
        tk.Button(btns, text="Close", font=F_SMALL, bg=C_BORDER,
                  fg=C_TEXT, relief="flat", cursor="hand2",
                  command=win.destroy).pack(side="right")
        refresh()

    def _owner_verify(self):
        if owner_guard is None:
            messagebox.showerror("Integrity",
                                 "Ownership module load nahi hua.")
            return
        st = owner_guard.verify_integrity(force=True)
        msg = (
            "State: %s\nSeal: %s\nEXE hash: %s\nAttribution: %s\n"
            "Checked: %s\nModified: %s\nMissing: %s\n\n%s"
            % (str(st.get("state", "")).upper(), st.get("seal_ok"),
               st.get("exe_ok"), st.get("attribution_ok"),
               st.get("checked"), st.get("modified") or "none",
               st.get("missing") or "none", st.get("message", "")))
        fn = (messagebox.showinfo if st.get("official")
              else messagebox.showwarning)
        fn("Integrity", msg)
        self._refresh_qanoon()

    def _owner_export_cert(self):
        if owner_guard is None:
            messagebox.showerror("Certificate",
                                 "Ownership module load nahi hua.")
            return
        dest = filedialog.asksaveasfilename(
            title="Owner certificate save karein",
            defaultextension=".json",
            initialfile="HMHS-owner-certificate.json",
            filetypes=[("JSON", "*.json")])
        if not dest:
            return
        path = owner_guard.export_certificate(dest)
        if path:
            messagebox.showinfo("Owner Certificate",
                                "Save ho gaya:\n%s" % path)
        else:
            messagebox.showerror("Owner Certificate", "Export fail.")

    def _owner_toggle_watermark(self):
        if owner_guard is None:
            return
        if not owner_guard.is_owner_unlocked():
            messagebox.showwarning("Owner Mode",
                                   "Pehle owner mode unlock karein.")
            return
        res = owner_guard.set_watermark(
            not owner_guard.watermark_enabled())
        messagebox.showinfo("Watermark", res.get("message", ""))
        self._refresh_qanoon()

    def _owner_reseal(self):
        if owner_guard is None:
            return
        if not owner_guard.is_owner_unlocked():
            messagebox.showwarning("Owner Mode",
                                   "Pehle owner mode unlock karein.")
            return
        res = owner_guard.seal_manifest(
            exe_path=sys.executable if FROZEN else None)
        messagebox.showinfo(
            "Re-seal",
            "Seal updated." if res.get("success")
            else res.get("message", "Failed"))
        self._refresh_qanoon()

    def _owner_rotate_key(self):
        if owner_guard is None:
            return
        if not owner_guard.is_owner_unlocked():
            messagebox.showwarning("Owner Mode",
                                   "Pehle owner mode unlock karein.")
            return
        res = owner_guard.rotate_owner_key()
        if res.get("success"):
            messagebox.showinfo(
                "New Owner Key",
                "Naya key (abhi save karein):\n\n%s"
                % res.get("new_key", ""))
        else:
            messagebox.showerror("Owner Key",
                                 res.get("message", "Failed"))
        self._refresh_qanoon()

    # ═════════════════════════════════════════════════════════════════
    # ABOUT PAGE
    # ═════════════════════════════════════════════════════════════════

    def _build_about_page(self):
        f = self.pages["about"].inner

        card = tk.Frame(f, bg=C_CARD, relief="ridge", bd=1)
        card.pack(fill="both", expand=True, padx=24, pady=24)

        tk.Label(card, text="ℹ️ About Hemomemo AI", font=F_H1,
                 bg=C_CARD, fg=C_GOLD).pack(anchor="w", padx=20, pady=(18, 4))
        self.about_text = tk.Text(card, height=18, font=F_FONT,
                                  bg=C_CARD2, fg=C_TEXT, relief="flat",
                                  padx=14, pady=12, wrap="word")
        self.about_text.pack(fill="both", expand=True, padx=20, pady=(0, 18))

    def _refresh_about(self):
        try:
            voices = self.voice_gen.list_voices()
            _ost = {}
            if owner_guard is not None:
                try:
                    _ost = owner_guard.status()
                except Exception:
                    _ost = {}
            _fp = _ost.get("fingerprint", "HMHS-9865-76E6-8E7F")
            _state = str(
                (_ost.get("integrity") or {}).get("state", "unsealed")
            ).upper()
            about = (
                "Hemomemo AI — Ultra-Realistic Desktop Video & Chat System\n\n"
                f"Version: {APP_VERSION}\n"
                "Owner: Hafiz Muhammed Huzaifa Shamim (HMHS)\n"
                f"Ownership fingerprint: {_fp}\n"
                "License: HMHS Proprietary License (future versions); v5.2.0 and earlier MIT\n"
                f"Integrity: {_state}\n"
                "Mode: EXE-first — koi .bat launcher nahi\n\n"
                "🌟 Features:\n"
                "• 100% Local AI — no cloud, no AI platform API, no LLM\n"
                "• Chat with local NumPy brain\n"
                f"• Text-to-Video: {self._safe_lib_line()}\n"
                "• 624 motion effects, 35 categories, max 5 min\n"
                "• Chat code replies: dark code block + Copy button\n"
                "• Video modify via new prompt (re-render)\n"
                f"• AI voice: local TTS ({len(voices)} voices found)\n"
                "• MP4 H.264 output + AAC voice/music mix\n"
                "• Local Digital Brain auto-connect (100% local, no UNC)\n"
                "• Local API server: manual Server ON/OFF (OFF by default)\n\n"
                f"📁 Folder: {ROOT}\n"
                f"🎬 ffmpeg: {self.video_engine.ffmpeg or 'NOT FOUND'}\n"
                f"🔗 Linking: {self.connection.master_path} (local brain)\n\n"
                "Official site: https://hemomemo-ai.netlify.app\n"
                "Official repo: https://github.com/noity0/hemomemo-ai\n"
                "Anti-rebrand: owner name, fingerprint, watermark and "
                "integrity seal protected.\n\n"
                "QANOON: 100% local, server OFF by default, no external AI."
            )
            self.about_text.delete("1.0", "end")
            self.about_text.insert("1.0", about)
        except Exception as e:
            _log(f"about: {e}")

    # ═════════════════════════════════════════════════════════════════
    # AUTO CONNECT / MAINTAIN / CLOSE
    # ═════════════════════════════════════════════════════════════════

    def _auto_connect(self):
        """Background auto-reconnect on start (hidden, no window)."""
        def work():
            try:
                res = quick_autoreconnect()
            except Exception as e:
                res = {"message": f"Auto-connect error: {e}"}
            self._post_ui( lambda r=res: self._auto_connect_done(r))

        threading.Thread(target=work, daemon=True).start()

    def _auto_connect_done(self, res):
        try:
            self._refresh_link_status()
            self._set_status(res.get("message", "Ready"))
        except Exception as e:
            _log(f"Auto-connect: {e}")

    def _auto_maintain_tick(self):
        """Har 2 minute background maintenance — UI block nahi hoti."""
        if not self._maintain_busy:
            self._maintain_busy = True

            def work():
                try:
                    res = self.connection.auto_maintain()
                except Exception as e:
                    res = {"error": str(e)}
                self._post_ui( lambda r=res: self._auto_maintain_done(r))

            threading.Thread(target=work, daemon=True).start()
        self.after(120000, self._auto_maintain_tick)

    def _auto_maintain_done(self, res):
        self._maintain_busy = False
        try:
            st = self.connection.get_status()
            junction = st.get("junction") or {}
            linked = (st.get("sync_status") == "linked"
                      or bool(junction.get("valid")))
            self.conn_label.configure(
                text=("🔗 Linked" if st.get("master_online")
                      else "🔗 Linked (offline-safe)") if linked
                else "🔗 Standalone",
                fg=C_GOLD if linked else C_DIM)
            if (res.get("reconnect") or {}).get("status") == "reconnected":
                self._set_status("Master wapas mil gaya — linked ✅")
                if self.pages["link"].winfo_ismapped():
                    self._refresh_link_status()
        except Exception:
            pass

    def _on_close(self):
        if self.is_generating:
            if not messagebox.askyesno(
                    "Stop?", "Video generate ho rahi hai. Band karna hai?"):
                return
        try:
            self.video_engine.cancel()
        except Exception:
            pass
        self.destroy()

    # ═════════════════════════════════════════════════════════════════
    # API SERVER (manual ON/OFF)
    # ═════════════════════════════════════════════════════════════════

    def _api_server_owned(self) -> bool:
        """True agar server isi app-process ne start kiya hai."""
        try:
            from server import hemomemo_server as _srv
            return bool(_srv.status().get("on"))
        except Exception:
            return False

    def _api_server_health_up(self) -> bool:
        """Port 8790 par koi Hemomemo server already chal raha hai?"""
        try:
            import urllib.request as _u
            with _u.urlopen("http://127.0.0.1:8790/health",
                            timeout=1.5) as _resp:
                body = _resp.read(4096).decode("utf-8", "replace")
            return "Hemomemo" in body
        except Exception:
            return False

    def _api_server_up(self) -> bool:
        return self._api_server_owned() or self._api_server_health_up()

    def _update_server_buttons(self, on: bool, owned: bool = True):
        try:
            if getattr(self, "api_server_toggle_btn", None) is not None:
                self.api_server_toggle_btn.configure(
                    text=("🔴 Server OFF" if on else "🟢 Server ON"),
                    bg=(C_DANGER if on else C_SUCCESS),
                    state="normal")
            if getattr(self, "server_toggle_btn", None) is not None:
                self.server_toggle_btn.configure(
                    text=("🌐 Server: ON" if on else "🌐 Server: OFF"),
                    bg=(C_SUCCESS if on else C_DANGER))
        except Exception:
            pass

    def _refresh_server_status(self):
        owned = self._api_server_owned()
        up = owned or self._api_server_health_up()
        if up:
            self._set_server_status(
                "API: http://127.0.0.1:8790  (ON)" if owned
                else "API: http://127.0.0.1:8790  (ON — doosra instance)")
        else:
            self._set_server_status("API: OFF")
        self._update_server_buttons(up, owned)
        return up

    def _api_server_started(self, url: str, external: bool = False):
        self._set_server_status(
            f"API: {url}  (ON — doosra instance)" if external
            else f"API: {url}  (ON)")
        self._update_server_buttons(True, not external)
        self._set_status(
            "API server already running (doosra instance)" if external
            else "API server running")

    def _api_server_failed(self, msg: str):
        self._set_server_status(f"API: {msg}")
        self._update_server_buttons(False)
        self._set_status("API server start/stop failed")
        _log(f"API server: {msg}")

    def _api_server_start(self, silent: bool = False):
        """Start local Hemomemo API server in background thread."""
        if self._api_server_up():
            self._refresh_server_status()
            if not silent:
                self._set_status("API server already running")
            return
        self._set_server_status("API: starting…")
        self._update_server_buttons(False)

        def work():
            try:
                from server import hemomemo_server as _srv
                r = _srv.start(port=8790, host="127.0.0.1")
                if not r.get("ok"):
                    # Port pehle se Hemomemo ke kisi doosre instance ke paas
                    # ho to usi ko running maano (master 24/7 case).
                    if self._api_server_health_up():
                        r = {"ok": True, "url": "http://127.0.0.1:8790",
                             "external": True}
                if r.get("ok"):
                    url = r.get("url", "http://127.0.0.1:8790")
                    external = bool(r.get("external"))
                    self._post_ui( lambda u=url, ex=external:
                               self._api_server_started(u, ex))
                else:
                    msg = r.get("error") or r.get("note") or "start failed"
                    self._post_ui( lambda m=msg: self._api_server_failed(m))
            except Exception as e:
                self._post_ui( lambda e=e: self._api_server_failed(str(e)))

        threading.Thread(target=work, daemon=True).start()

    def _api_server_stopped(self):
        self._set_server_status("API: OFF")
        self._update_server_buttons(False)
        self._set_status("API server off — app fully local chalti hai")

    def _api_server_stop(self, confirm: bool = True):
        owned = self._api_server_owned()
        up = owned or self._api_server_health_up()
        if not up:
            self._refresh_server_status()
            self._set_status("API server already off")
            return
        if not owned:
            if confirm:
                messagebox.showinfo(
                    "Server OFF",
                    "Ye server kisi doosre Hemomemo instance ne start kiya hai.\n\n"
                    "Us instance ke API page se Server OFF dabayein, ya us app ko "
                    "band kar dein.")
            return
        if confirm and not messagebox.askyesno(
                "Server OFF",
                "Local API server band karein?\n\n"
                "Chat, coding aur video generation chalti rahegi — sirf "
                "API/website band hogi."):
            return
        self._set_server_status("API: stopping…")
        self._update_server_buttons(True)

        def work():
            try:
                from server import hemomemo_server as _srv
                r = _srv.stop()
                note = str(r.get("note", ""))
                if r.get("ok") or "chal hi nahi" in note:
                    self._post_ui( self._api_server_stopped)
                else:
                    msg = r.get("error") or note or "stop failed"
                    self._post_ui( lambda m=msg: self._api_server_failed(m))
            except Exception as e:
                self._post_ui( lambda e=e: self._api_server_failed(str(e)))

        threading.Thread(target=work, daemon=True).start()

    def _toggle_api_server(self):
        if self._api_server_up():
            self._api_server_stop()
        else:
            self._api_server_start()

    def start_api_server(self):
        """Manually start the local API server (kept for compatibility).

        App launch par ye khud NAHI chalta — sirf user ke Server ON
        button se API server start hota hai.
        """
        self._api_server_start(silent=True)

def _autostart_entry_state() -> str:
    """Windows startup entry ka state batao — bina kuch badle."""
    try:
        import winreg
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Run")
        try:
            winreg.QueryValueEx(key, "HemomemoLinkHub")
            return "present"
        finally:
            winreg.CloseKey(key)
    except FileNotFoundError:
        return "absent"
    except Exception:
        return "unknown"


# ═════════════════════════════════════════════════════════════════════
# MAIN
# ═════════════════════════════════════════════════════════════════════

def main():
    # UTF-8 safe on Windows console (windowed EXE me stdout None ho sakta hai)
    try:
        if sys.stdout:
            sys.stdout.reconfigure(encoding="utf-8")
        if sys.stderr:
            sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

    # Background silent link mode (manual/scheduler call — koi autostart
    # entry khud se register nahi hoti).
    if "--silent-link" in sys.argv:
        try:
            from linking.connection_system import ConnectionHub
            hub = ConnectionHub()
            hub.auto_maintain()
        except Exception as e:
            _log(f"silent-link: {e}")
        return

    if "--version" in sys.argv:
        print(f"Hemomemo AI {APP_VERSION}")
        return

    # ── Headless SERVER self-test: ON/OFF button handlers, no mouse ──
    if "--selftest-server" in sys.argv:
        import json as _json
        import time as _time
        try:
            idx = sys.argv.index("--selftest-server")
            out = (sys.argv[idx + 1] if idx + 1 < len(sys.argv)
                   else os.path.join(ROOT, "output", "selftest_server.json"))
        except Exception:
            out = os.path.join(ROOT, "output", "selftest_server.json")
        report = {"started": datetime.datetime.now().isoformat(),
                  "frozen": FROZEN, "root": ROOT}
        try:
            app = HemomemoDesktopApp()
            app.withdraw()
            app.update()
            report["off_at_startup"] = not app._api_server_up()
            report["autostart_at_startup"] = _autostart_entry_state()

            app._api_server_start()
            deadline = _time.time() + 45
            while _time.time() < deadline and not app._api_server_up():
                app.update()
                _time.sleep(0.25)
            report["on_after_start"] = app._api_server_up()

            app._api_server_stop(confirm=False)
            deadline = _time.time() + 30
            while _time.time() < deadline and app._api_server_up():
                app.update()
                _time.sleep(0.25)
            report["off_after_stop"] = not app._api_server_up()
            report["autostart_after_run"] = _autostart_entry_state()
            report["ok"] = bool(
                report.get("off_at_startup")
                and report.get("on_after_start")
                and report.get("off_after_stop")
                and report.get("autostart_at_startup") == "absent"
                and report.get("autostart_after_run") == "absent")
        except Exception as e:
            report["error"] = str(e)
            report["traceback"] = traceback.format_exc()
        report["finished"] = datetime.datetime.now().isoformat()
        try:
            os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                _json.dump(report, f, indent=2, ensure_ascii=True)
        except Exception:
            pass
        return

    # ── Headless UI test: farewell + fenced code + Copy button ──────
    if "--selftest-ui" in sys.argv:
        import json as _json
        try:
            idx = sys.argv.index("--selftest-ui")
            out = (sys.argv[idx + 1] if idx + 1 < len(sys.argv)
                   else os.path.join(ROOT, "output", "selftest_ui.json"))
        except Exception:
            out = os.path.join(ROOT, "output", "selftest_ui.json")
        report = {"started": datetime.datetime.now().isoformat(),
                  "frozen": FROZEN, "root": ROOT}
        root = None
        try:
            from model.understand import understand as _understand
            social = {}
            for phrase in ("bye", "goodbye", "allah hafiz", "khuda hafiz",
                           "salam", "thanks"):
                social[phrase] = _understand(phrase).get("social", "")
            report["social"] = social

            sample = ("Ye raha code:\n```python\n"
                      "def hello():\n    print('hello')\n```\nShukriya.")
            parts = HemomemoDesktopApp._split_code_blocks(sample)
            report["fence_parts"] = [
                (kind, (val[0] if kind == "code" else val[:40]))
                for kind, val in parts]
            report["has_python_fence"] = any(
                kind == "code" and val[0] == "python"
                for kind, val in parts)

            root = tk.Tk()
            root.withdraw()

            class _Shim:
                pass

            shim = _Shim()
            shim.clipboard_clear = root.clipboard_clear
            shim.clipboard_append = root.clipboard_append
            shim.clipboard_get = root.clipboard_get
            shim.update_idletasks = root.update_idletasks
            shim.after = root.after
            shim._copy_code = (
                lambda c, b=None: HemomemoDesktopApp._copy_code(shim, c, b))
            shim._reset_copy_btn = lambda b=None: None

            parent = tk.Frame(root)
            parent.pack()
            lang, code = next(v for k, v in parts if k == "code")
            HemomemoDesktopApp._render_code_block(
                shim, parent, lang, code)
            root.update()

            def _walk(w):
                for c in w.winfo_children():
                    yield c
                    yield from _walk(c)

            btns = [w for w in _walk(root)
                    if w.winfo_class() == "Button"
                    and "Copy" in str(w.cget("text"))]
            report["copy_buttons"] = len(btns)
            if btns:
                btns[0].invoke()
                root.update()
                report["clipboard"] = root.clipboard_get()
                report["clipboard_ok"] = (report["clipboard"] == code)

            from model.generate import chat_once as _chat_once
            reply = _chat_once(
                "python code likho jo fibonacci calculate kare")
            reply = reply if isinstance(reply, str) else str(reply)
            report["chat_code_fence"] = "```" in reply
            report["chat_code_python"] = "```python" in reply.lower()
            report["chat_code_def"] = "def " in reply

            report["ok"] = bool(
                all(social.get(p) == "farewell" for p in (
                    "bye", "goodbye", "allah hafiz", "khuda hafiz"))
                and social.get("salam") == "greet"
                and report.get("has_python_fence")
                and report.get("copy_buttons") == 1
                and report.get("clipboard_ok")
                and report.get("chat_code_fence")
                and report.get("chat_code_python")
                and report.get("chat_code_def"))
        except Exception as e:
            report["error"] = str(e)
            report["traceback"] = traceback.format_exc()
        finally:
            try:
                if root is not None:
                    root.destroy()
            except Exception:
                pass
        report["finished"] = datetime.datetime.now().isoformat()
        try:
            os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                _json.dump(report, f, indent=2, ensure_ascii=True)
        except Exception:
            pass
        return

    # ── Headless self-test (used to verify the packaged EXE) ─────────
    if "--selftest-video" in sys.argv:
        import json as _json
        try:
            idx = sys.argv.index("--selftest-video")
            out = (sys.argv[idx + 1] if idx + 1 < len(sys.argv)
                   else os.path.join(ROOT, "output", "selftest_result.json"))
        except Exception:
            out = os.path.join(ROOT, "output", "selftest_result.json")

        report = {"started": datetime.datetime.now().isoformat(),
                  "frozen": FROZEN, "root": ROOT}
        try:
            from video.ultra_video_engine import UltraVideoEngine
            eng = UltraVideoEngine()
            report["ffmpeg"] = eng.ffmpeg
            report["ffmpeg_exists"] = bool(
                eng.ffmpeg and os.path.exists(eng.ffmpeg))
            report["engine"] = {}

            def prog(p, s):
                report["engine"]["last_pct"] = p
                report["engine"]["last_status"] = s

            r = eng.generate_from_prompt(
                "A cat fighting with dog in heavy rain at night, cinematic",
                duration=3, width=640, height=360, fps=24,
                quality="medium", enable_voice=True,
                voice_text="Hemomemo EXE test. Local voice is working.",
                progress_callback=prog)
            report["engine"]["generate"] = {
                k: r.get(k) for k in (
                    "success", "video_path", "voice_path", "audio_path",
                    "duration", "resolution", "fps", "file_size",
                    "generation_time", "error")}
            if r.get("success"):
                vp = r["video_path"]
                report["engine"]["video_exists"] = os.path.exists(vp)
                report["engine"]["video_size"] = (
                    os.path.getsize(vp) if os.path.exists(vp) else 0)
                m = eng.modify_video(
                    vp, "make it sunrise, 2 seconds",
                    original_prompt=r["ai_specs"].get("custom_prompt"),
                    progress_callback=prog)
                report["engine"]["modify"] = {
                    k: m.get(k) for k in (
                        "success", "video_path", "file_size", "duration",
                        "generation_time", "error")}
        except Exception as e:
            report["engine_error"] = str(e)
            report["traceback"] = traceback.format_exc()

        # ── UI path test: real desktop widgets → generate → result ──
        try:
            app = HemomemoDesktopApp()
            app.withdraw()
            app._show_page("video")
            app.vid_prompt.delete("1.0", "end")
            app.vid_prompt.insert(
                "1.0", "A glowing dragon flying over a castle at sunset")
            app.vid_dur.delete(0, "end")
            app.vid_dur.insert(0, "5")
            app.vid_res.set("640x360")
            app.vid_fps.delete(0, "end")
            app.vid_fps.insert(0, "24")
            app.vid_quality.set("medium")
            app.vid_voice_var.set(True)
            app.vid_voice_text.delete("1.0", "end")
            app.vid_voice_text.insert(
                "1.0", "Desktop app video generation is working.")
            report["ui"] = {"started": datetime.datetime.now().isoformat()}
            state = {"last": -1, "done": False}

            def _capture_ui():
                if state["done"]:
                    return
                state["done"] = True
                res = app.video_result
                if res:
                    report["ui"]["result"] = {
                        k: res.get(k) for k in (
                            "success", "video_path", "voice_path", "file_size",
                            "duration", "resolution", "fps", "generation_time",
                            "error")}
                    report["ui"]["video_exists"] = os.path.exists(
                        res.get("video_path") or "")
                else:
                    report["ui"]["failed_text"] = app.result_text.cget("text")
                report["ui"]["finished"] = datetime.datetime.now().isoformat()
                try:
                    app.destroy()
                except Exception:
                    pass

            def _poll():
                if state["done"]:
                    return
                pct = app._last_pct
                if pct != state["last"]:
                    state["last"] = pct
                    report["ui"]["pct"] = pct
                txt = app.result_text.cget("text") or ""
                if ((app.video_result is not None and not app.is_generating) or
                        (txt.startswith("❌") and not app.is_generating)):
                    _capture_ui()
                    return
                app.after(250, _poll)

            app._video_generate()
            app.after(250, _poll)
            app.after(900000, _capture_ui)  # safety timeout
            app.mainloop()
        except Exception as e:
            report["ui_error"] = str(e)
            report["ui_traceback"] = traceback.format_exc()

        report["finished"] = datetime.datetime.now().isoformat()
        try:
            os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                _json.dump(report, f, indent=2, ensure_ascii=True)
        except Exception:
            pass
        return

    app = HemomemoDesktopApp()
    # Koi Windows-autostart entry khud se nahi banti. App sirf tab chalti
    # hai jab user khud khole. Autostart ek explicit user choice hai.
    app.mainloop()


if __name__ == "__main__":
    main()
