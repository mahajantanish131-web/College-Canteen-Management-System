from tkinter import *
import tkinter.messagebox as msg
from connection import connect
from view_menu import ViewMenu
from view_cart import ViewCart
from my_orders import MyOrders
from edit_profile_user import EditProfile
from change_password_user import ChangePassword


class Main:

    def __init__(self, id, name):
        self.id = id
        self.name = name

        self.root = Tk()
        self.root.title("User Dashboard")
        self.root.state("zoomed")
        self.root.configure(bg="#f4f6f9")

        self.mainMenu = Menu(self.root)
        self.root.config(menu=self.mainMenu)

        # User Menu
        self.userMenu = Menu(self.mainMenu, tearoff=0)
        self.mainMenu.add_cascade(
            label="User Menu",
            menu=self.userMenu
        )

        self.userMenu.add_command(
            label="View Menu",
            command=self.viewMenu
        )

        self.userMenu.add_command(
            label="View Cart",
            command=self.viewCart
        )

        self.userMenu.add_command(
            label="View Profile",
            command=self.viewProfile
        )

        self.userMenu.add_command(
            label="My Orders",
            command=self.myOrders
        )

        # Profile Menu
        self.profileMenu = Menu(self.mainMenu, tearoff=0)
        self.mainMenu.add_cascade(
            label="Profile",
            menu=self.profileMenu
        )

        self.profileMenu.add_command(
            label="Edit Profile",
            command=self.editProfile
        )

        self.profileMenu.add_command(
            label="Change Password",
            command=self.changePassword
        )

        self.profileMenu.add_command(
            label="Logout",
            command=self.logout
        )

        # ================= HEADER =================
        self.header = Frame(
            self.root,
            bg="#1f2937",
            height=100
        )
        self.header.pack(fill=X)
        self.header.pack_propagate(False)

        self.mainLabel = Label(
            self.header,
            text=f"Welcome, {self.name}",
            font=("Segoe UI", 26, "bold"),
            fg="white",
            bg="#1f2937"
        )
        self.mainLabel.pack(side=LEFT, padx=40, pady=25)

        self.subLabel = Label(
            self.header,
            text="College Canteen Management System",
            font=("Segoe UI", 11),
            fg="#9ca3af",
            bg="#1f2937"
        )
        self.subLabel.pack(side=LEFT, pady=(38, 0))

        Button(
            self.header,
            text="LOGOUT",
            font=("Segoe UI", 10, "bold"),
            bg="#ef4444",
            fg="white",
            bd=0,
            cursor="hand2",
            activebackground="#dc2626",
            activeforeground="white",
            command=self.logout
        ).pack(side=RIGHT, padx=40, ipadx=10, ipady=6)

        # ================= MAIN AREA =================
        self.menuFrame = Frame(
            self.root,
            bg="#f4f6f9"
        )
        self.menuFrame.pack(pady=50)

        # ---- Menu Card (Canteen Menu / Cart) ----
        self.canteenMenuFrame = LabelFrame(
            self.menuFrame,
            text="  Canteen  ",
            font=("Segoe UI", 13, "bold"),
            bg="white",
            fg="#1e3d59",
            padx=35,
            pady=25,
            bd=2,
            relief=SOLID
        )
        self.canteenMenuFrame.grid(row=0, column=0, padx=25)

        Label(
            self.canteenMenuFrame,
            text="Browse food items\nand add to your cart",
            font=("Segoe UI", 9),
            bg="white",
            fg="#7f8c8d",
            justify=CENTER
        ).pack(pady=(0, 12))

        Button(
            self.canteenMenuFrame,
            text="VIEW MENU",
            width=20,
            height=2,
            font=("Segoe UI", 11, "bold"),
            bg="#e67e22",
            fg="white",
            bd=0,
            cursor="hand2",
            activebackground="#d35400",
            activeforeground="white",
            command=self.viewMenu
        ).pack(pady=10)

        Button(
            self.canteenMenuFrame,
            text="VIEW CART",
            width=20,
            height=2,
            font=("Segoe UI", 11, "bold"),
            bg="#16a085",
            fg="white",
            bd=0,
            cursor="hand2",
            activebackground="#138a72",
            activeforeground="white",
            command=self.viewCart
        ).pack(pady=10)

        # ---- User Menu Frame ----
        self.userMenuFrame = LabelFrame(
            self.menuFrame,
            text="  User Menu  ",
            font=("Segoe UI", 13, "bold"),
            bg="white",
            fg="#1e3d59",
            padx=35,
            pady=25,
            bd=2,
            relief=SOLID
        )
        self.userMenuFrame.grid(row=0, column=1, padx=25)

        Button(
            self.userMenuFrame,
            text="View Profile",
            width=20,
            height=2,
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb",
            fg="white",
            bd=0,
            cursor="hand2",
            activebackground="#1d4ed8",
            activeforeground="white",
            command=self.viewProfile
        ).pack(pady=10)

        Button(
            self.userMenuFrame,
            text="My Orders",
            width=20,
            height=2,
            font=("Segoe UI", 11, "bold"),
            bg="#10b981",
            fg="white",
            bd=0,
            cursor="hand2",
            activebackground="#059669",
            activeforeground="white",
            command=self.myOrders
        ).pack(pady=10)

        # ---- Profile Frame ----
        self.profileMenuFrame = LabelFrame(
            self.menuFrame,
            text="  Profile  ",
            font=("Segoe UI", 13, "bold"),
            bg="white",
            fg="#1e3d59",
            padx=35,
            pady=25,
            bd=2,
            relief=SOLID
        )
        self.profileMenuFrame.grid(row=0, column=2, padx=25)

        Button(
            self.profileMenuFrame,
            text="Edit Profile",
            width=20,
            height=2,
            font=("Segoe UI", 11, "bold"),
            bg="#f59e0b",
            fg="white",
            bd=0,
            cursor="hand2",
            activebackground="#d97706",
            activeforeground="white",
            command=self.editProfile
        ).pack(pady=10)

        Button(
            self.profileMenuFrame,
            text="Change Password",
            width=20,
            height=2,
            font=("Segoe UI", 11, "bold"),
            bg="#8b5cf6",
            fg="white",
            bd=0,
            cursor="hand2",
            activebackground="#7c3aed",
            activeforeground="white",
            command=self.changePassword
        ).pack(pady=10)

        self.root.mainloop()

    def viewMenu(self):
        self.root.withdraw()
        ViewMenu(user_id=self.id, user_name=self.name, parent=self.root)

    def viewCart(self):
        self.root.withdraw()
        ViewCart(user_id=self.id, user_name=self.name, parent=self.root)

    def viewProfile(self):
        con = connect()
        cur = con.cursor()
        try:
            cur.execute(
                "SELECT name,email,mobile,gender FROM `user` WHERE id=%s",
                (self.id,)
            )
            row = cur.fetchone()
            if row:
                msg.showinfo(
                    "My Profile",
                    f"Name: {row[0]}\nEmail: {row[1]}\nMobile: {row[2]}\nGender: {row[3]}"
                )
            else:
                msg.showerror("Error", "Profile not found")
        except Exception as e:
            msg.showerror("Database Error", str(e))
        finally:
            con.close()

    def myOrders(self):
        self.root.withdraw()
        MyOrders(user_id=self.id, user_name=self.name, parent=self.root)

    def editProfile(self):
        self.root.withdraw()
        EditProfile(user_id=self.id, parent=self.root)

    def changePassword(self):
        self.root.withdraw()
        ChangePassword(user_id=self.id, parent=self.root)

    def logout(self):
        self.root.destroy()


if __name__ == "__main__":
    Main(1, "Tanish Mahajan")