from tkinter import *
from tkinter import messagebox
from connection import connect
import re


class AddUser:

    def save_user(self):

        name = self.txt_name.get().strip()
        email = self.txt_email.get().strip()
        mobile = self.txt_mobile.get().strip()
        password = self.txt_password.get().strip()
        gender = self.gender.get()

        if name == "" or email == "" or mobile == "" or password == "" or gender == "":
            messagebox.showerror("Error", "All fields are required")
            return

        email_pattern = r"^[\w\.-]+@gmail\.com$"

        if not re.match(email_pattern, email):
            messagebox.showerror("Error", "Email must be a valid Gmail address (example@gmail.com)")
            return

        if not re.fullmatch(r"\d{10}", mobile):
            messagebox.showerror("Error", "Mobile number must be exactly 10 digits")
            return

        try:
            con = connect()
            cur = con.cursor()

            q = """
            INSERT INTO `user`
            (name, email, mobile, password, gender)
            VALUES (%s, %s, %s, %s, %s)
            """

            cur.execute(
                q,
                (
                    name,
                    email,
                    mobile,
                    password,
                    gender
                )
            )

            con.commit()
            con.close()

            messagebox.showinfo("Success", "User Added Successfully")

            self.txt_name.delete(0, END)
            self.txt_email.delete(0, END)
            self.txt_mobile.delete(0, END)
            self.txt_password.delete(0, END)
            self.gender.set("")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def clear(self):
        self.txt_name.delete(0, END)
        self.txt_email.delete(0, END)
        self.txt_mobile.delete(0, END)
        self.txt_password.delete(0, END)
        self.gender.set("")

    def __init__(self):

        self.root = Tk()
        self.root.title("College Canteen Management System")
        self.root.geometry("900x600")
        self.root.config(bg="#ecf0f1")
        self.root.resizable(False, False)

        # ================= HEADER =================
        header = Frame(self.root, bg="#2c3e50", height=80)
        header.pack(fill=X)

        Label(
            header,
            text="COLLEGE CANTEEN MANAGEMENT SYSTEM",
            bg="#2c3e50",
            fg="white",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=20)

        # ================= LEFT PANEL =================
        left_panel = Frame(self.root, bg="#34495e", width=250)
        left_panel.pack(side=LEFT, fill=Y)

        Label(
            left_panel,
            text="ADD USER",
            bg="#34495e",
            fg="white",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=50)

        Label(
            left_panel,
            text="Manage Users\nQuickly & Easily",
            bg="#34495e",
            fg="white",
            font=("Segoe UI", 14)
        ).pack()

        # ================= MAIN FORM =================
        form_frame = Frame(
            self.root,
            bg="white",
            bd=3,
            relief=RIDGE
        )
        form_frame.place(x=300, y=120, width=550, height=420)

        Label(
            form_frame,
            text="User Information",
            bg="white",
            fg="#2c3e50",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=20)

        # Name
        Label(
            form_frame,
            text="Full Name",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).place(x=50, y=80)

        self.txt_name = Entry(
            form_frame,
            font=("Segoe UI", 11),
            bd=2
        )
        self.txt_name.place(x=180, y=80, width=300)

        # Email
        Label(
            form_frame,
            text="Email",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).place(x=50, y=130)

        self.txt_email = Entry(
            form_frame,
            font=("Segoe UI", 11),
            bd=2
        )
        self.txt_email.place(x=180, y=130, width=300)

        # Mobile
        Label(
            form_frame,
            text="Mobile",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).place(x=50, y=180)

        mobile_vcmd = (
            self.root.register(
                lambda p: (p.isdigit() and len(p) <= 10) or p == ""
            ),
            "%P"
        )

        self.txt_mobile = Entry(
            form_frame,
            font=("Segoe UI", 11),
            bd=2,
            validate="key",
            validatecommand=mobile_vcmd
        )
        self.txt_mobile.place(x=180, y=180, width=300)

        # Password
        Label(
            form_frame,
            text="Password",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).place(x=50, y=230)

        self.txt_password = Entry(
            form_frame,
            font=("Segoe UI", 11),
            bd=2,
            show="*"
        )
        self.txt_password.place(x=180, y=230, width=300)

        # Gender
        Label(
            form_frame,
            text="Gender",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).place(x=50, y=280)

        self.gender = StringVar()

        gender_frame = Frame(form_frame, bg="white")
        gender_frame.place(x=180, y=275)

        Radiobutton(
            gender_frame,
            text="Male",
            variable=self.gender,
            value="Male",
            bg="white",
            font=("Segoe UI", 10)
        ).pack(side=LEFT, padx=10)

        Radiobutton(
            gender_frame,
            text="Female",
            variable=self.gender,
            value="Female",
            bg="white",
            font=("Segoe UI", 10)
        ).pack(side=LEFT, padx=10)

        # Buttons
        Button(
            form_frame,
            text="SAVE USER",
            command=self.save_user,
            bg="#27ae60",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            cursor="hand2",
            bd=0,
            width=15
        ).place(x=120, y=340)

        Button(
            form_frame,
            text="CLEAR",
            command=self.clear,
            bg="#e74c3c",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            cursor="hand2",
            bd=0,
            width=15
        ).place(x=290, y=340)

        # ================= FOOTER =================
        footer = Frame(self.root, bg="#2c3e50", height=35)
        footer.pack(side=BOTTOM, fill=X)

        Label(
            footer,
            text="© College Canteen Management System",
            bg="#2c3e50",
            fg="white",
            font=("Segoe UI", 9)
        ).pack(pady=5)

        self.root.mainloop()


AddUser()