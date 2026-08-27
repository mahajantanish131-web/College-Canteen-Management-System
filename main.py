from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import theme as t
import os
import importlib


class Main:

    _admin_login_mod = None
    _user_login_mod = None

    def openAdminLogin(self):
        self.root.withdraw()

        if Main._admin_login_mod is None:
            import admin_login
            Main._admin_login_mod = admin_login
        else:
            importlib.reload(Main._admin_login_mod)

        self.root.deiconify()

    def openUserLogin(self):
        self.root.withdraw()

        if Main._user_login_mod is None:
            import user_login
            Main._user_login_mod = user_login
        else:
            importlib.reload(Main._user_login_mod)

        self.root.deiconify()

    def __init__(self):

        self.root = Tk()
        self.root.title("College Canteen Management System")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)
        self.root.state("zoomed")

        # ================= BACKGROUND IMAGE =================

        base_dir = os.path.dirname(os.path.abspath(__file__))
        bg_path = os.path.join(base_dir, "assets", "background.png")

        if not os.path.exists(bg_path):
            messagebox.showerror(
                "Missing Image",
                f"Could not find:\n{bg_path}\n\n"
                "Make sure an 'assets' folder sits next to main.py, "
                "with background.png inside it."
            )
            self.root.destroy()
            return

        bg_image = Image.open(bg_path).resize((1000, 600))
        self.bg_photo = ImageTk.PhotoImage(bg_image)  # kept as self. attr so it isn't garbage collected

        Label(self.root, image=self.bg_photo).place(x=0, y=0, relwidth=1, relheight=1)

        # ================= CENTER CARD =================

        card = t.rounded_card(self.root)
        card.place(relx=0.5, rely=0.5, anchor=CENTER, width=460, height=380)

        Label(card, text="🍽", font=("Segoe UI Emoji", 44), bg=t.CARD).pack(pady=(35, 5))

        Label(card, text="COLLEGE CANTEEN", font=t.F_BRAND, bg=t.CARD, fg=t.NAVY).pack()

        Label(card, text="MANAGEMENT SYSTEM", font=t.F_LABEL, bg=t.CARD,
              fg=t.TEXT_MUTED).pack(pady=(0, 30))

        t.styled_button(
            card, "ADMIN LOGIN", bg=t.NAVY, command=self.openAdminLogin,
            icon="👨‍💼", width=26, height=2
        ).pack(pady=8)

        t.styled_button(
            card, "USER LOGIN", bg=t.INFO_BLUE, command=self.openUserLogin,
            icon="🎓", width=26, height=2
        ).pack(pady=8)

        self.root.mainloop()


if __name__ == "__main__":
    Main()