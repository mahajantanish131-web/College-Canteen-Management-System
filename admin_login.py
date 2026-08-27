from connection import connect
from tkinter import *
import tkinter.messagebox as msg


class Main:

    def __init__(self):

        self.root = Tk()
        self.root.title("Admin Login")
        self.root.geometry("900x550")
        self.root.configure(bg="#e9eef5")
        self.root.resizable(False, False)

        # ================= HEADER =================

        header = Frame(
            self.root,
            bg="#1e3a8a",
            height=80
        )
        header.pack(fill=X)

        Label(
            header,
            text="COLLEGE CANTEEN MANAGEMENT SYSTEM",
            bg="#1e3a8a",
            fg="white",
            font=("Arial", 24, "bold")
        ).pack(pady=20)

        # ================= LOGIN FRAME =================

        loginFrame = Frame(
            self.root,
            bg="white",
            bd=2,
            relief=RIDGE
        )

        loginFrame.place(
            relx=0.5,
            rely=0.55,
            anchor=CENTER,
            width=450,
            height=320
        )

        Label(
            loginFrame,
            text="ADMIN LOGIN",
            bg="white",
            fg="#1e3a8a",
            font=("Arial", 22, "bold")
        ).pack(pady=20)

        formFrame = Frame(
            loginFrame,
            bg="white"
        )
        formFrame.pack()

        font = ("Arial", 14)

        Label(
            formFrame,
            text="Email",
            bg="white",
            font=font
        ).grid(row=0, column=0, padx=10, pady=15, sticky=W)

        Label(
            formFrame,
            text="Password",
            bg="white",
            font=font
        ).grid(row=1, column=0, padx=10, pady=15, sticky=W)

        self.txt1 = Entry(
            formFrame,
            font=font,
            width=25,
            bd=2
        )
        self.txt1.grid(row=0, column=1, padx=10)

        self.txt2 = Entry(
            formFrame,
            font=font,
            width=25,
            show="*",
            bd=2
        )
        self.txt2.grid(row=1, column=1, padx=10)

        Button(
            loginFrame,
            text="LOGIN",
            bg="#2563eb",
            fg="white",
            font=("Arial", 14, "bold"),
            width=15,
            bd=0,
            cursor="hand2",
            command=self.insertOrders
        ).pack(pady=25)

        Label(
            self.root,
            text="Admin Panel",
            bg="#e9eef5",
            fg="gray",
            font=("Arial", 10)
        ).pack(side=BOTTOM, pady=10)

        self.root.mainloop()

    def insertOrders(self):

        self.email = self.txt1.get()
        self.password = self.txt2.get()

        if self.email == "" or self.password == "":
            msg.showwarning(
                "Warning",
                "Please enter all fields"
            )

        else:

            self.conn = connect()
            self.cr = self.conn.cursor()

            q = f"""
            select * from admin
            where email='{self.email}'
            and password='{self.password}'
            """

            self.cr.execute(q)

            result = self.cr.fetchone()

            if result == None:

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

                id = result[0]
                name = result[1]

                import admin_dashboard
                admin_dashboard.Main(id, name)


obj = Main()