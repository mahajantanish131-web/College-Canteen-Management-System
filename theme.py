"""
theme.py
=========================================================
Shared visual design system for the College Canteen
Management System.

Every screen imports from here so the whole app looks
like ONE product instead of 17 separate windows.

Import style used everywhere:
    import theme as t
=========================================================
"""

from tkinter import *
from tkinter import ttk

# ================= COLOUR PALETTE =================
# "Canteen" brand = warm food-orange + deep navy trust colour

PRIMARY        = "#0A3563"   # canteen orange (buttons / brand)
PRIMARY_DARK   = "#c9431a"   # gradient end / hover
PRIMARY_LIGHT  = "#ffe4d6"   # soft chips / highlights

NAVY           = "#0f172a"   # admin brand colour
NAVY_LIGHT     = "#1e293b"

SKY            = "#38bdf8"
SUCCESS        = "#22c55e"
SUCCESS_DARK   = "#15803d"
DANGER         = "#ef4444"
DANGER_DARK    = "#b91c1c"
WARNING        = "#f59e0b"
INFO_BLUE      = "#3b82f6"
PURPLE         = "#8b5cf6"
TEAL           = "#14b8a6"

BG             = "#f4f6fb"   # page background
CARD           = "#ffffff"   # card background
BORDER         = "#e5e7eb"
TEXT_DARK      = "#1f2937"
TEXT_MUTED     = "#6b7280"
TEXT_SOFT      = "#9ca3af"

# ================= FONTS =================

F_BRAND   = ("Segoe UI", 24, "bold")
F_TITLE   = ("Segoe UI", 19, "bold")
F_SUB     = ("Segoe UI", 11)
F_LABEL   = ("Segoe UI", 11, "bold")
F_ENTRY   = ("Segoe UI", 12)
F_BTN     = ("Segoe UI", 11, "bold")
F_SMALL   = ("Segoe UI", 9)
F_CHIP    = ("Segoe UI", 9, "bold")


# ================= HELPERS =================

def _clamp(v):
    return max(0, min(255, v))


def shade(hex_color, amount):
    """Lighten (positive) or darken (negative) a hex colour."""
    hex_color = hex_color.lstrip("#")
    r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
    r, g, b = _clamp(r + amount), _clamp(g + amount), _clamp(b + amount)
    return f"#{r:02x}{g:02x}{b:02x}"


def gradient_header(parent, height=110, c1=PRIMARY, c2=PRIMARY_DARK,
                     icon="🍽", title="", subtitle="", right_text=""):
    """
    Draws a smooth left-to-right gradient banner with a big icon,
    title, subtitle and (optional) right-aligned text (e.g. user name).
    Returns the Canvas so callers can place extra widgets on top if needed.
    """
    canvas = Canvas(parent, height=height, highlightthickness=0, bd=0)
    canvas.pack(fill=X, side=TOP)

    def draw(event=None):
        canvas.delete("grad")
        w = max(canvas.winfo_width(), 10)
        steps = 60
        r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
        r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
        for i in range(steps):
            nr = int(r1 + (r2 - r1) * i / steps)
            ng = int(g1 + (g2 - g1) * i / steps)
            nb = int(b1 + (b2 - b1) * i / steps)
            color = f"#{nr:02x}{ng:02x}{nb:02x}"
            x0 = i * w / steps
            x1 = (i + 1) * w / steps + 1
            canvas.create_rectangle(x0, 0, x1, height, fill=color, outline=color, tags="grad")

        canvas.create_text(34, height * 0.34, text=f"{icon}  {title}",
                            anchor="w", font=F_BRAND, fill="white", tags="grad")
        if subtitle:
            canvas.create_text(38, height * 0.68, text=subtitle,
                                anchor="w", font=F_SUB, fill="#ffe8dc", tags="grad")
        if right_text:
            canvas.create_text(w - 30, height * 0.5, text=right_text,
                                anchor="e", font=("Segoe UI", 12, "bold"), fill="white", tags="grad")

    canvas.bind("<Configure>", draw)
    return canvas


def rounded_card(parent, bg=CARD, border=BORDER, **kwargs):
    """A clean flat 'card' panel — the workhorse container of the app."""
    return Frame(parent, bg=bg, highlightbackground=border, highlightthickness=1, **kwargs)


def section_label(parent, icon, text, bg=CARD, fg=TEXT_DARK):
    return Label(parent, text=f"{icon}  {text}", font=F_TITLE, bg=bg, fg=fg)


def chip(parent, text, bg, fg="white"):
    """Small pill/badge — used for status, roles, categories etc."""
    return Label(parent, text=text, font=F_CHIP, bg=bg, fg=fg, padx=10, pady=3)


def styled_button(parent, text, bg, command=None, fg="white",
                   width=20, height=2, font=F_BTN, icon=""):
    label = f"{icon}  {text}" if icon else text
    btn = Button(parent, text=label, bg=bg, fg=fg, font=font, bd=0,
                 cursor="hand2", activebackground=shade(bg, -20),
                 activeforeground=fg, width=width, height=height, command=command)
    btn.bind("<Enter>", lambda e: btn.config(bg=shade(bg, -18)))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn


def styled_entry(parent, show=None, width=28, font=F_ENTRY):
    e = Entry(parent, font=font, width=width, bd=1, relief=SOLID,
              highlightthickness=1, highlightbackground=BORDER,
              highlightcolor=PRIMARY, show=show)
    return e


def field(parent, label_text, icon="", show=None, width=28):
    """Standard label-above-entry field block. Returns the Entry widget."""
    wrap = Frame(parent, bg=parent["bg"])
    wrap.pack(fill=X, pady=8)
    Label(wrap, text=f"{icon} {label_text}".strip(), font=F_LABEL,
          bg=parent["bg"], fg=TEXT_DARK).pack(anchor="w")
    e = styled_entry(wrap, show=show, width=width)
    e.pack(fill=X, ipady=6, pady=(4, 0))
    return e


def style_treeview(accent=PRIMARY):
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", rowheight=32, font=("Segoe UI", 10),
                     background=CARD, fieldbackground=CARD, foreground=TEXT_DARK,
                     borderwidth=0)
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"),
                     background=accent, foreground="white", relief=FLAT)
    style.map("Treeview.Heading", background=[("active", shade(accent, -15))])
    style.map("Treeview", background=[("selected", PRIMARY_LIGHT)],
              foreground=[("selected", TEXT_DARK)])
    return style


def empty_state(parent, icon, text):
    Label(parent, text=f"{icon}\n{text}", font=("Segoe UI", 13), bg=parent["bg"],
          fg=TEXT_SOFT, justify=CENTER).pack(pady=60)


STATUS_COLORS = {
    "Pending":   WARNING,
    "Accepted":  INFO_BLUE,
    "Preparing": PURPLE,
    "Delivered": SUCCESS,
    "active":    SUCCESS,
    "inactive":  DANGER,
}