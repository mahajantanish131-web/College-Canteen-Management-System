from tkinter import *
from tkinter import ttk, messagebox
from connection import connect


class Category:

    def db(self):
        return connect()

    def load(self):

        con = self.db()
        cur = con.cursor()

        cur.execute("SELECT * FROM category")

        self.tv.delete(*self.tv.get_children())

        for row in cur.fetchall():
            self.tv.insert("", END, values=row)

        con.close()

    def save(self):

        if self.txt_name.get().strip() == "":
            messagebox.showerror(
                "Error",
                "Category Name Required"
            )
            return

        con = self.db()
        cur = con.cursor()

        try:

            cur.execute(
                """
                INSERT INTO category
                (name, description)
                VALUES (%s, %s)
                """,
                (
                    self.txt_name.get().strip(),
                    self.txt_desc.get("1.0", END).strip()
                )
            )

            con.commit()

            messagebox.showinfo(
                "Success",
                "Category Added Successfully"
            )

            self.clear()
            self.load()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

        finally:
            con.close()

    def clear(self):

        self.txt_name.delete(0, END)
        self.txt_search.delete(0, END)
        self.txt_desc.delete("1.0", END)

    def select(self, event):

        row = self.tv.focus()

        if row:

            data = self.tv.item(row)["values"]

            self.txt_name.delete(0, END)
            self.txt_desc.delete("1.0", END)

            self.txt_name.insert(0, data[0])
            self.txt_desc.insert("1.0", data[1])

    def search(self):

        name = self.txt_search.get().strip()

        if name == "":
            self.load()
            return

        con = self.db()
        cur = con.cursor()

        cur.execute(
            "SELECT * FROM category WHERE name LIKE %s",
            ("%" + name + "%",)
        )

        rows = cur.fetchall()

        self.tv.delete(*self.tv.get_children())

        for row in rows:
            self.tv.insert("", END, values=row)

        con.close()

    def delete(self):

        name = self.txt_name.get()

        if name == "":
            messagebox.showerror(
                "Error",
                "Select Category First"
            )
            return

        con = self.db()
        cur = con.cursor()

        cur.execute(
            "DELETE FROM category WHERE name=%s",
            (name,)
        )

        con.commit()
        con.close()

        messagebox.showinfo(
            "Success",
            "Category Deleted Successfully"
        )

        self.clear()
        self.load()

    def __init__(self):

        self.root = Tk()
        self.root.title(
            "College Canteen Management System - Manage Categories"
        )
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
            text="📂 CATEGORY DETAILS",
            font=("Segoe UI", 18, "bold"),
            bg="white",
            fg="#1e3d59"
        ).pack(pady=15)

        Label(
            left,
            text="🔍 Search Category",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=20)

        self.txt_search = Entry(
            left,
            font=("Segoe UI", 11),
            width=30
        )
        self.txt_search.pack(padx=20, pady=5)

        Button(
            left,
            text="🔍 SEARCH",
            bg="#2980b9",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.search
        ).pack(pady=5)

        Label(
            left,
            text="📁 Category Name",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 0))

        self.txt_name = Entry(
            left,
            font=("Segoe UI", 11),
            width=30
        )
        self.txt_name.pack(padx=20, pady=5)

        Label(
            left,
            text="📝 Description",
            bg="white",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=20)

        self.txt_desc = Text(
            left,
            width=30,
            height=8,
            font=("Segoe UI", 10)
        )
        self.txt_desc.pack(padx=20, pady=5)

        Button(
            left,
            text="➕ ADD CATEGORY",
            bg="#27ae60",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=20,
            command=self.save
        ).pack(pady=8)

        Button(
            left,
            text="🗑 DELETE",
            bg="#e74c3c",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=20,
            command=self.delete
        ).pack(pady=8)

        Button(
            left,
            text="🔄 CLEAR",
            bg="#3498db",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=20,
            command=self.clear
        ).pack(pady=8)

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
            text="📋 MANAGE CATEGORIES",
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

        cols = (
            "name",
            "description"
        )

        self.tv = ttk.Treeview(
            right,
            columns=cols,
            show="headings"
        )

        self.tv.heading(
            "name",
            text="CATEGORY NAME"
        )

        self.tv.heading(
            "description",
            text="DESCRIPTION"
        )

        self.tv.column(
            "name",
            width=250,
            anchor=CENTER
        )

        self.tv.column(
            "description",
            width=650,
            anchor=W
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
            height=500
        )

        scrollbar.place(
            x=940,
            y=60,
            height=500
        )

        Button(
            right,
            text="📋 SHOW ALL",
            bg="#27ae60",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            command=self.load
        ).place(
            x=20,
            y=570
        )

        self.tv.bind(
            "<ButtonRelease-1>",
            self.select
        )

        self.load()

        self.root.mainloop()


if __name__ == "__main__":
    Category()
