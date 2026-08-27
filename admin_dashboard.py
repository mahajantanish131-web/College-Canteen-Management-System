from tkinter import *
from tkinter import messagebox
import add_admin
import manage_admin
import manage_category
import manage_menu
import edit_profile_admin
import change_password_admin
import manage_orders


class Main:

    def __init__(self, id, name):

        self.id = id
        self.name = name

        self.root = Tk()
        self.root.title("🍽 College Canteen Management System")
        self.root.geometry("1500x850")
        self.root.state("zoomed")
        self.root.configure(bg="#0f172a")

        # ================= MENU BAR =================

        self.mainMenu = Menu(
            self.root,
            bg="#1e293b",
            fg="white",
            activebackground="#38bdf8",
            activeforeground="black"
        )

        self.root.config(menu=self.mainMenu)

        self.adminMenu = Menu(
            self.mainMenu,
            tearoff=0,
            bg="#1e293b",
            fg="white"
        )

        self.mainMenu.add_cascade(
            label="⚙ Admin Menu",
            menu=self.adminMenu
        )

        self.adminMenu.add_command(
            label="➕ Add Admin",
            command=self.openAddAdmin
        )

        self.adminMenu.add_command(
            label="👨‍💼 Manage Admin",
            command=self.openManageAdmin
        )

        self.adminMenu.add_command(
            label="📂 Manage Category",
            command=self.openManageCategory
        )

        self.adminMenu.add_command(
            label="🍔 Manage Menu",
            command=self.openManageMenu
        )

        self.adminMenu.add_command(
            label="📦 Orders Management",
            command=self.openManageOrders
        )

        self.profileMenu = Menu(
            self.mainMenu,
            tearoff=0,
            bg="#1e293b",
            fg="white"
        )

        self.mainMenu.add_cascade(
            label="👤 Profile",
            menu=self.profileMenu
        )

        self.profileMenu.add_command(
            label="✏ Edit Profile",
            command=self.openEditProfile
        )

        self.profileMenu.add_command(
            label="🔑 Change Password",
            command=self.openChangePassword
        )

        self.profileMenu.add_separator()

        self.profileMenu.add_command(
            label="🚪 Logout",
            command=self.root.destroy
        )

        # ================= HEADER =================

        header = Frame(
            self.root,
            bg="#1e293b",
            height=100
        )

        header.pack(fill=X)

        Label(
            header,
            text="🍽 COLLEGE CANTEEN MANAGEMENT SYSTEM",
            font=("Segoe UI", 28, "bold"),
            fg="#38bdf8",
            bg="#1e293b"
        ).pack(pady=10)

        Label(
            header,
            text=f"👋 Welcome, {self.name}",
            font=("Segoe UI", 16, "bold"),
            fg="white",
            bg="#1e293b"
        ).pack()

        # ================= DASHBOARD TITLE =================

        Label(
            self.root,
            text="📊 ADMIN DASHBOARD",
            font=("Segoe UI", 24, "bold"),
            fg="#facc15",
            bg="#0f172a"
        ).pack(pady=20)

       # ================= MAIN FRAME =================

        mainFrame = Frame(
            self.root,
            bg="#0f172a"
        )

        mainFrame.pack(pady=20)

        # ================= ADMIN SECTION =================

        adminFrame = LabelFrame(
            mainFrame,
            text=" ⚙ ADMIN MANAGEMENT ",
            font=("Segoe UI", 14, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
            padx=25,
            pady=25
        )

        adminFrame.grid(
            row=0,
            column=0,
            padx=20
        )

        Button(
            adminFrame,
            text="➕ ADD ADMIN",
            font=("Segoe UI", 12, "bold"),
            bg="#22c55e",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.openAddAdmin
        ).pack(pady=10)

        Button(
            adminFrame,
            text="👨‍💼 MANAGE ADMIN",
            font=("Segoe UI", 12, "bold"),
            bg="#3b82f6",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.openManageAdmin
        ).pack(pady=10)

        # ================= MENU MANAGEMENT SECTION =================

        menuFrame = LabelFrame(
            mainFrame,
            text=" 🍔 MENU MANAGEMENT ",
            font=("Segoe UI", 14, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
            padx=25,
            pady=25
        )

        menuFrame.grid(
            row=0,
            column=1,
            padx=20
        )

        Button(
            menuFrame,
            text="📂 MANAGE CATEGORY",
            font=("Segoe UI", 12, "bold"),
            bg="#f59e0b",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.openManageCategory
        ).pack(pady=10)

        Button(
            menuFrame,
            text="🍔 MANAGE MENU",
            font=("Segoe UI", 12, "bold"),
            bg="#ec4899",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.openManageMenu
        ).pack(pady=10)

        # ================= PROFILE SECTION =================

        profileFrame = LabelFrame(
            mainFrame,
            text=" 👤 PROFILE ",
            font=("Segoe UI", 14, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
            padx=25,
            pady=25
        )

        profileFrame.grid(
            row=0,
            column=3,
            padx=20
        )

        Button(
            profileFrame,
            text="✏ EDIT PROFILE",
            font=("Segoe UI", 12, "bold"),
            bg="#8b5cf6",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.openEditProfile
        ).pack(pady=10)

        Button(
            profileFrame,
            text="🔑 CHANGE PASSWORD",
            font=("Segoe UI", 12, "bold"),
            bg="#06b6d4",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.openChangePassword
        ).pack(pady=10)

        Button(
            profileFrame,
            text="🚪 LOGOUT",
            font=("Segoe UI", 12, "bold"),
            bg="#ef4444",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.root.destroy
        ).pack(pady=10)

        # ================= ORDERS MANAGEMENT SECTION =================

        ordersFrame = LabelFrame(
            mainFrame,
            text=" 📦 ORDERS MANAGEMENT ",
            font=("Segoe UI", 14, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
            padx=25,
            pady=25
        )

        ordersFrame.grid(
            row=0,
            column=2,
            padx=20
        )

        Button(
            ordersFrame,
            text="📦 MANAGE ORDERS",
            font=("Segoe UI", 12, "bold"),
            bg="#0ea5e9",
            fg="white",
            width=22,
            height=2,
            bd=0,
            command=self.openManageOrders
        ).pack(pady=10)

        # ================= DASHBOARD CARDS =================

        cardFrame = Frame(
            self.root,
            bg="#0f172a"
        )

        cardFrame.pack(pady=30)

        self.createCard(cardFrame, "👨‍💼", "Admins", "Manage Staff", 0)
        self.createCard(cardFrame, "📂", "Categories", "Food Categories", 1)
        self.createCard(cardFrame, "🍔", "Menu", "Food Items", 2)
        self.createCard(cardFrame, "📈", "Reports", "Analytics", 3)

        # ================= FOOTER =================

        footer = Label(
            self.root,
            text="Developed by Tanish Mahajan © 2026",
            font=("Segoe UI", 10, "bold"),
            bg="#1e293b",
            fg="white"
        )

        footer.pack(
            side=BOTTOM,
            fill=X
        )

        self.root.mainloop()

    # ================= CARD FUNCTION =================

    def createCard(self, parent, icon, title, subtitle, col):

        card = Frame(
            parent,
            bg="#1e293b",
            width=220,
            height=150
        )

        card.grid(
            row=0,
            column=col,
            padx=20
        )

        Label(
            card,
            text=icon,
            font=("Segoe UI Emoji", 40),
            bg="#1e293b",
            fg="#38bdf8"
        ).pack(pady=10)

        Label(
            card,
            text=title,
            font=("Segoe UI", 14, "bold"),
            bg="#1e293b",
            fg="white"
        ).pack()

        Label(
            card,
            text=subtitle,
            font=("Segoe UI", 10),
            bg="#1e293b",
            fg="lightgray"
        ).pack()

    # ================= FUNCTIONS =================

    def openAddAdmin(self):
        try:
            add_admin.AddAdmin()
        except Exception as e:
            messagebox.showerror(
                "Add Admin Error",
                str(e)
            )

    def openManageAdmin(self):
        try:
            manage_admin.Admin()
        except Exception as e:
            messagebox.showerror(
                "Manage Admin Error",
                str(e)
            )

    def openManageCategory(self):
        try:
            manage_category.Category()
        except Exception as e:
            messagebox.showerror(
                "Manage Category Error",
                str(e)
            )

    def openManageMenu(self):
        try:
            manage_menu.Menu()
        except Exception as e:
            messagebox.showerror(
                "Manage Menu Error",
                str(e)
            )

    def openManageOrders(self):
        try:
            manage_orders.Orders()
        except Exception as e:
            messagebox.showerror(
                "Orders Management Error",
                str(e)
            )

    def openEditProfile(self):
        edit_profile_admin.EditProfile(self.id, self.name)

    def openChangePassword(self):
        change_password_admin.ChangePassword(self.id, self.name)


if __name__ == "__main__":
    Main(1, "Tanish Mahajan")