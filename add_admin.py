from tkinter import *
from tkinter import ttk, messagebox
from connection import connect
from manage_admin import Admin
import re


class AddAdmin:

    def save_admin(self):

        name = self.txt_name.get().strip()
        email = self.txt_email.get().strip()
        mobile = self.txt_mobile.get().strip()
        password = self.txt_password.get().strip()
        role = self.cmb_role.get().strip()

        if name == "" or email == "" or mobile == "" or password == "" or role == "":
            messagebox.showerror("Error", "All fields are required")
            return

        email_pattern = r"^[\w\.-]+@gmail\.com$"

        if not re.match(email_pattern, email):
            messagebox.showerror("Error", "Email must be a valid Gmail address (example@gmail.com)")
            return

        if not re.fullmatch(r"\d{10}", mobile):
            messagebox.showerror("Error", "Mobile number must be exactly 10 digits")
            return

        if role not in ("Admin", "Super Admin"):
            messagebox.showerror("Error", "Select a valid Role")
            return

        try:
            con = connect()
            cur = con.cursor()

            query = """
            INSERT INTO admin
            (name,email,mobile,password,role)
            VALUES(%s,%s,%s,%s,%s)
            """

            cur.execute(
                query,
                (name, email, mobile, password, role)
            )

            con.commit()
            con.close()

            messagebox.showinfo(
                "Success",
                "Admin Added Successfully"
            )

            self.clear_fields()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

    def clear_fields(self):
        self.txt_name.delete(0, END)
        self.txt_email.delete(0, END)
        self.txt_mobile.delete(0, END)
        self.txt_password.delete(0, END)
        self.cmb_role.set("")

    def __init__(self):

        self.root = Tk()
        self.root.title("College Canteen Management System")
        self.root.geometry("1200x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#ecf0f1")

        # ================= HEADER =================

        header = Frame(
            self.root,
            bg="#1e3d59",
            height=100
        )
        header.pack(fill=X)

        Label(
            header,
            text="🍔 COLLEGE CANTEEN MANAGEMENT SYSTEM",
            font=("Segoe UI", 28, "bold"),
            bg="#1e3d59",
            fg="white"
        ).pack(pady=20)

        # ================= LEFT PANEL =================

        left_panel = Frame(
            self.root,
            bg="#16324f",
            width=250
        )
        left_panel.place(
            x=0,
            y=100,
            width=250,
            height=600
        )

        Label(
            left_panel,
            text="🍽",
            font=("Arial", 80),
            bg="#16324f",
            fg="white"
        ).pack(pady=30)

        Label(
            left_panel,
            text="ADMIN PANEL",
            font=("Segoe UI", 18, "bold"),
            bg="#16324f",
            fg="white"
        ).pack()

        Label(
            left_panel,
            text="Manage College\nCanteen System",
            font=("Segoe UI", 12),
            bg="#16324f",
            fg="lightgray"
        ).pack(pady=10)

        # ================= MAIN CARD =================

        card = Frame(
            self.root,
            bg="white",
            bd=2,
            relief=RIDGE
        )

        card.place(
            relx=0.58,
            rely=0.55,
            anchor="center",
            width=750,
            height=500
        )

        Label(
            card,
            text="👨‍💼 ADD NEW ADMIN",
            font=("Segoe UI", 24, "bold"),
            bg="white",
            fg="#1e3d59"
        ).pack(pady=20)

        # ================= FORM =================

        form = Frame(
            card,
            bg="white"
        )
        form.pack(pady=10)

        # Name
        Label(
            form,
            text="👤 Name",
            font=("Segoe UI", 13, "bold"),
            bg="white"
        ).grid(row=0, column=0, padx=20, pady=12, sticky="w")

        self.txt_name = Entry(
            form,
            font=("Segoe UI", 14),
            width=30,
            relief=SOLID,
            bd=1
        )
        self.txt_name.grid(row=0, column=1, pady=12)

        # Email
        Label(
            form,
            text="📧 Email",
            font=("Segoe UI", 13, "bold"),
            bg="white"
        ).grid(row=1, column=0, padx=20, pady=12, sticky="w")

        self.txt_email = Entry(
            form,
            font=("Segoe UI", 14),
            width=30,
            relief=SOLID,
            bd=1
        )
        self.txt_email.grid(row=1, column=1, pady=12)

        # Mobile
        Label(
            form,
            text="📱 Mobile",
            font=("Segoe UI", 13, "bold"),
            bg="white"
        ).grid(row=2, column=0, padx=20, pady=12, sticky="w")

        mobile_vcmd = (
            self.root.register(
                lambda p: (p.isdigit() and len(p) <= 10) or p == ""
            ),
            "%P"
        )

        self.txt_mobile = Entry(
            form,
            font=("Segoe UI", 14),
            width=30,
            relief=SOLID,
            bd=1,
            validate="key",
            validatecommand=mobile_vcmd
        )
        self.txt_mobile.grid(row=2, column=1, pady=12)

        # Password
        Label(
            form,
            text="🔒 Password",
            font=("Segoe UI", 13, "bold"),
            bg="white"
        ).grid(row=3, column=0, padx=20, pady=12, sticky="w")

        self.txt_password = Entry(
            form,
            font=("Segoe UI", 14),
            width=30,
            relief=SOLID,
            bd=1,
            show="*"
        )
        self.txt_password.grid(row=3, column=1, pady=12)

        # Role
        Label(
            form,
            text="🛡 Role",
            font=("Segoe UI", 13, "bold"),
            bg="white"
        ).grid(row=4, column=0, padx=20, pady=12, sticky="w")

        self.cmb_role = ttk.Combobox(
            form,
            font=("Segoe UI", 14),
            width=28,
            state="readonly",
            values=["Admin", "Super Admin"]
        )
        self.cmb_role.grid(row=4, column=1, pady=12)

        # Buttons Frame
        btn_frame = Frame(
            card,
            bg="white"
        )
        btn_frame.pack(pady=25)

        Button(
            btn_frame,
            text="💾 SAVE ADMIN",
            font=("Segoe UI", 13, "bold"),
            bg="#27ae60",
            fg="white",
            cursor="hand2",
            width=18,
            height=2,
            command=self.save_admin
        ).grid(row=0, column=0, padx=10)

        Button(
            btn_frame,
            text="🗑 CLEAR",
            font=("Segoe UI", 13, "bold"),
            bg="#e74c3c",
            fg="white",
            cursor="hand2",
            width=18,
            height=2,
            command=self.clear_fields
        ).grid(row=0, column=1, padx=10)

        # ================= FOOTER =================

        footer = Label(
            self.root,
            text="© 2026 College Canteen Management System | Admin Management Module",
            font=("Segoe UI", 10),
            bg="#ecf0f1",
            fg="gray"
        )

        footer.pack(side=BOTTOM, pady=10)

        self.root.mainloop()


if __name__ == "__main__":
    AddAdmin()