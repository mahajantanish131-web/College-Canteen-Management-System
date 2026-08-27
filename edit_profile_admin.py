from tkinter import *
from tkinter import messagebox
from connection import connect


class EditProfile:

    def load(self):
        con = connect()
        cur = con.cursor()
        cur.execute("SELECT name,email,mobile FROM admin WHERE id=%s", (self.admin_id,))
        row = cur.fetchone()
        con.close()

        if row:
            self.txt_name.insert(0, row[0])
            self.txt_email.insert(0, row[1])
            self.txt_mobile.insert(0, row[2])

    def save(self):
        name = self.txt_name.get().strip()
        email = self.txt_email.get().strip()
        mobile = self.txt_mobile.get().strip()

        if name == "" or email == "" or mobile == "":
            messagebox.showwarning("Warning", "All fields are required")
            return

        con = connect()
        cur = con.cursor()

        cur.execute(
            "UPDATE admin SET name=%s, email=%s, mobile=%s WHERE id=%s",
            (name, email, mobile, self.admin_id)
        )

        con.commit()
        con.close()

        messagebox.showinfo("Success", "Profile Updated Successfully")
        self.root.destroy()

    def __init__(self, admin_id, admin_name=""):
        self.admin_id = admin_id

        self.root = Tk()
        self.root.title("Edit Profile")
        self.root.geometry("680x600")
        self.root.configure(bg="#ecf0f1")
        self.root.resizable(False, False)

        Frame(self.root, bg="#1e3d59", height=95).pack(fill=X)

        Label(
            self.root, text="EDIT PROFILE", font=("Segoe UI", 24, "bold"),
            bg="#1e3d59", fg="white"
        ).place(x=200, y=30)

        form = Frame(self.root, bg="#ecf0f1")
        form.pack(pady=65)

        labels = ["Name", "Email", "Mobile"]
        self.txt_name = Entry(form, font=("Segoe UI", 14), width=30)
        self.txt_email = Entry(form, font=("Segoe UI", 14), width=30)
        self.txt_mobile = Entry(form, font=("Segoe UI", 14), width=30)

        entries = [self.txt_name, self.txt_email, self.txt_mobile]

        for i, text in enumerate(labels):
            Label(form, text=text, bg="#ecf0f1", font=("Segoe UI", 13, "bold")).grid(
                row=i, column=0, padx=20, pady=25, sticky="w"
            )
            entries[i].grid(row=i, column=1, padx=20, pady=25, ipady=6)

        Button(
            self.root, text="SAVE CHANGES", bg="#27ae60", fg="white",
            font=("Segoe UI", 14, "bold"), bd=0, width=24, height=2,
            cursor="hand2", command=self.save
        ).pack(pady=20)

        self.load()
        self.root.mainloop()


if __name__ == "__main__":
    EditProfile(1, "Tanish Mahajan")