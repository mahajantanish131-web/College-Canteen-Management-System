from tkinter import *
from tkinter import ttk, messagebox
from connection import connect


class Admin:

    def db(self):
        return connect()

    # ================= LOAD DATA =================

    def load(self):

        con = self.db()
        cur = con.cursor()

        cur.execute("SELECT * FROM admin")

        self.tv.delete(*self.tv.get_children())

        for row in cur.fetchall():
            self.tv.insert("", END, values=row)

        con.close()

    # ================= SEARCH =================

    def search(self):

        keyword = self.search_txt.get().strip()

        if keyword == "":
            self.load()
            return

        con = self.db()
        cur = con.cursor()

        cur.execute("""
            SELECT * FROM admin
            WHERE CAST(id AS CHAR) LIKE %s
            OR name LIKE %s
            OR email LIKE %s
            OR mobile LIKE %s
            OR password LIKE %s
            OR role LIKE %s
            OR status LIKE %s
        """, (
            "%" + keyword + "%",
            "%" + keyword + "%",
            "%" + keyword + "%",
            "%" + keyword + "%",
            "%" + keyword + "%",
            "%" + keyword + "%",
            "%" + keyword + "%"
        ))

        self.tv.delete(*self.tv.get_children())

        for row in cur.fetchall():
            self.tv.insert("", END, values=row)

        con.close()

    # ================= CLEAR =================

    def clear(self):

        for i in self.txt:
            i.delete(0, END)

    # ================= SELECT =================

    def select(self, event):

        row = self.tv.focus()

        if row:

            data = self.tv.item(row)["values"]

            self.clear()

            for i in range(len(data)):
                self.txt[i].insert(0, data[i])

    # ================= UPDATE =================

    def update(self):

        if self.txt[0].get() == "":
            messagebox.showerror(
                "Error",
                "Please Select an Admin First"
            )
            return

        con = self.db()
        cur = con.cursor()

        cur.execute("""
            UPDATE admin
            SET
                name=%s,
                email=%s,
                mobile=%s,
                password=%s,
                role=%s,
                status=%s
            WHERE id=%s
        """, (
            self.txt[1].get(),
            self.txt[2].get(),
            self.txt[3].get(),
            self.txt[4].get(),
            self.txt[5].get(),
            self.txt[6].get(),
            self.txt[0].get()
        ))

        con.commit()
        con.close()

        messagebox.showinfo(
            "Success",
            "Admin Updated Successfully"
        )

        self.load()

    # ================= DELETE =================

    def delete(self):

        if self.txt[0].get() == "":
            messagebox.showerror(
                "Error",
                "Please Select an Admin First"
            )
            return

        if not messagebox.askyesno(
            "Confirm",
            "Delete Selected Admin?"
        ):
            return

        con = self.db()
        cur = con.cursor()

        cur.execute(
            "DELETE FROM admin WHERE id=%s",
            (self.txt[0].get(),)
        )

        con.commit()
        con.close()

        messagebox.showinfo(
            "Success",
            "Admin Deleted Successfully"
        )

        self.clear()
        self.load()

    # ================= UI =================

    def __init__(self):

        self.root = Tk()
        self.root.title("College Canteen Management System - Manage Admin")
        self.root.geometry("1400x750")
        self.root.configure(bg="#ecf0f1")
        self.root.resizable(False, False)

        # HEADER

        header = Frame(
            self.root,
            bg="#1e3d59",
            height=90
        )
        header.pack(fill=X)

        Label(
            header,
            text="🍔 COLLEGE CANTEEN MANAGEMENT SYSTEM",
            font=("Segoe UI", 28, "bold"),
            bg="#1e3d59",
            fg="white"
        ).pack(pady=18)

        # LEFT PANEL

        left = Frame(
            self.root,
            bg="white",
            bd=3,
            relief=RIDGE
        )

        left.place(
            x=20,
            y=110,
            width=350,
            height=600
        )

        Label(
            left,
            text="👨‍💼 ADMIN DETAILS",
            font=("Segoe UI", 18, "bold"),
            bg="white",
            fg="#1e3d59"
        ).pack(pady=15)

        labels = [
            "ID",
            "Name",
            "Email",
            "Mobile",
            "Password",
            "Role",
            "Status"
        ]

        self.txt = []

        form = Frame(left, bg="white")
        form.pack()

        for i, text in enumerate(labels):

            Label(
                form,
                text=text,
                bg="white",
                font=("Segoe UI", 11, "bold")
            ).grid(
                row=i,
                column=0,
                padx=10,
                pady=10,
                sticky="w"
            )

            e = Entry(
                form,
                font=("Segoe UI", 11),
                width=25
            )

            e.grid(
                row=i,
                column=1,
                padx=10,
                pady=10
            )

            self.txt.append(e)

        # BUTTONS

        Button(
            left,
            text="✏ UPDATE",
            bg="#27ae60",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=20,
            command=self.update
        ).pack(pady=5)

        Button(
            left,
            text="🗑 DELETE",
            bg="#e74c3c",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=20,
            command=self.delete
        ).pack(pady=5)

        Button(
            left,
            text="🔄 CLEAR",
            bg="#3498db",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=20,
            command=self.clear
        ).pack(pady=5)

        # RIGHT PANEL

        right = Frame(
            self.root,
            bg="white",
            bd=3,
            relief=RIDGE
        )

        right.place(
            x=390,
            y=110,
            width=980,
            height=600
        )

        Label(
            right,
            text="📋 MANAGE ADMINS",
            font=("Segoe UI", 18, "bold"),
            bg="white",
            fg="#1e3d59"
        ).pack(pady=10)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 11, "bold")
        )

        columns = (
            "id",
            "name",
            "email",
            "mobile",
            "password",
            "role",
            "status"
        )

        self.tv = ttk.Treeview(
            right,
            columns=columns,
            show="headings"
        )

        for col in columns:

            self.tv.heading(
                col,
                text=col.upper()
            )

            self.tv.column(
                col,
                width=130,
                anchor=CENTER
            )

        scrollbar = Scrollbar(
            right,
            orient=VERTICAL,
            command=self.tv.yview
        )

        self.tv.configure(
            yscrollcommand=scrollbar.set
        )

        self.tv.place(
            x=10,
            y=60,
            width=930,
            height=430
        )

        scrollbar.place(
            x=940,
            y=60,
            height=430
        )

        # SEARCH

        Label(
            right,
            text="🔍 Search",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).place(x=10, y=520)

        self.search_txt = Entry(
            right,
            font=("Segoe UI", 11),
            width=30
        )

        self.search_txt.place(
            x=100,
            y=520
        )

        Button(
            right,
            text="🔍 SEARCH",
            bg="#2980b9",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.search
        ).place(x=380, y=515)

        Button(
            right,
            text="📋 SHOW ALL",
            bg="#27ae60",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.load
        ).place(x=500, y=515)

        self.tv.bind(
            "<ButtonRelease-1>",
            self.select
        )

        self.load()

        self.root.mainloop()


if __name__ == "__main__":
    Admin()
