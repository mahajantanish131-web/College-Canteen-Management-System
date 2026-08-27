from connection import connect
from tkinter import *
import tkinter.messagebox as msg
import user_dashboard


class UserLogin:

    def __init__(self):

        self.root = Tk()
        self.root.title("User Login")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)
        self.root.configure(bg="white")

        # ================= LEFT PANEL =================

        self.leftFrame = Frame(
            self.root,
            bg="#2563eb",
            width=400
        )
        self.leftFrame.pack(
            side=LEFT,
            fill=Y
        )

        Label(
            self.leftFrame,
            text="COLLEGE\nCANTEEN",
            bg="#2563eb",
            fg="white",
            font=("Segoe UI", 32, "bold"),
            justify=LEFT
        ).place(
            x=50,
            y=140
        )

        Label(
            self.leftFrame,
            text="User Portal",
            bg="#2563eb",
            fg="#dbeafe",
            font=("Segoe UI", 16)
        ).place(
            x=55,
            y=290
        )

        Label(
            self.leftFrame,
            text="Order Food Easily",
            bg="#2563eb",
            fg="white",
            font=("Segoe UI", 12)
        ).place(
            x=55,
            y=330
        )

        # ================= RIGHT PANEL =================

        self.rightFrame = Frame(
            self.root,
            bg="white"
        )
        self.rightFrame.pack(
            side=RIGHT,
            fill=BOTH,
            expand=True
        )

        Label(
            self.rightFrame,
            text="Welcome",
            bg="white",
            fg="#1f2937",
            font=("Segoe UI", 28, "bold")
        ).place(
            x=130,
            y=90
        )

        Label(
            self.rightFrame,
            text="Login to your account",
            bg="white",
            fg="gray",
            font=("Segoe UI", 12)
        ).place(
            x=135,
            y=140
        )

        # ================= EMAIL =================

        Label(
            self.rightFrame,
            text="Email Address",
            bg="white",
            fg="#1f2937",
            font=("Segoe UI", 12, "bold")
        ).place(
            x=130,
            y=220
        )

        self.txt1 = Entry(
            self.rightFrame,
            font=("Segoe UI", 14),
            bd=2,
            relief=SOLID
        )

        self.txt1.place(
            x=130,
            y=255,
            width=350,
            height=40
        )

        # ================= PASSWORD =================

        Label(
            self.rightFrame,
            text="Password",
            bg="white",
            fg="#1f2937",
            font=("Segoe UI", 12, "bold")
        ).place(
            x=130,
            y=325
        )

        self.txt2 = Entry(
            self.rightFrame,
            font=("Segoe UI", 14),
            show="*",
            bd=2,
            relief=SOLID
        )

        self.txt2.place(
            x=130,
            y=360,
            width=350,
            height=40
        )

        # ================= LOGIN BUTTON =================

        Button(
            self.rightFrame,
            text="LOGIN",
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            font=("Segoe UI", 14, "bold"),
            bd=0,
            cursor="hand2",
            command=self.userLogin
        ).place(
            x=130,
            y=450,
            width=350,
            height=45
        )

        self.root.mainloop()

    def userLogin(self):

        email = self.txt1.get()
        password = self.txt2.get()

        if email == "" or password == "":
            msg.showwarning(
                "Warning",
                "Please enter all fields"
            )
            return

        try:

            conn = connect()
            cr = conn.cursor()

            q = """
            SELECT * FROM `user`
            WHERE email=%s
            AND password=%s
            AND status='active'
            """

            cr.execute(
                q,
                (
                    email,
                    password
                )
            )

            result = cr.fetchone()

            if result is None:

                msg.showwarning(
                    "Warning",
                    "Invalid Email/Password"
                )

            else:

                msg.showinfo(
                    "Success",
                    "Login Successful"
                )

                self.root.destroy()

                user_id = result[0]
                user_name = result[1]

                print("User ID:", user_id)
                print("User Name:", user_name)

                user_dashboard.Main(user_id, user_name)

            conn.close()

        except Exception as e:

            msg.showerror(
                "Database Error",
                str(e)
            )


obj = UserLogin()