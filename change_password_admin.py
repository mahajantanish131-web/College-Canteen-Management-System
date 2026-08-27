from tkinter import *
from tkinter import messagebox
from connection import connect


class ChangePassword:

    def save(self):
        old_pwd = self.txt_old.get().strip()
        new_pwd = self.txt_new.get().strip()
        confirm_pwd = self.txt_confirm.get().strip()

        if old_pwd == "" or new_pwd == "" or confirm_pwd == "":
            messagebox.showwarning("Warning", "All fields are required")
            return

        if new_pwd != confirm_pwd:
            messagebox.showwarning("Warning", "New Password and Confirm Password do not match")
            return

        con = connect()
        cur = con.cursor()

        cur.execute(
            "SELECT id FROM admin WHERE id=%s AND password=%s",
            (self.admin_id, old_pwd)
        )

        if cur.fetchone() is None:
            con.close()
            messagebox.showwarning("Warning", "Current Password is Incorrect")
            return

        cur.execute(
            "UPDATE admin SET password=%s WHERE id=%s",
            (new_pwd, self.admin_id)
        )

        con.commit()
        con.close()

        messagebox.showinfo("Success", "Password Changed Successfully")
        self.root.destroy()

    def __init__(self, admin_id, admin_name=""):
        self.admin_id = admin_id

        self.root = Tk()
        self.root.title("Change Password")
        self.root.geometry("680x600")
        self.root.configure(bg="#ecf0f1")
        self.root.resizable(False, False)

        Frame(self.root, bg="#1e3d59", height=95).pack(fill=X)

        Label(
            self.root, text="CHANGE PASSWORD", font=("Segoe UI", 24, "bold"),
            bg="#1e3d59", fg="white"
        ).place(x=155, y=30)

        form = Frame(self.root, bg="#ecf0f1")
        form.pack(pady=65)

        labels = ["Current Password", "New Password", "Confirm Password"]
        self.txt_old = Entry(form, font=("Segoe UI", 14), width=26, show="*")
        self.txt_new = Entry(form, font=("Segoe UI", 14), width=26, show="*")
        self.txt_confirm = Entry(form, font=("Segoe UI", 14), width=26, show="*")

        entries = [self.txt_old, self.txt_new, self.txt_confirm]

        for i, text in enumerate(labels):
            Label(form, text=text, bg="#ecf0f1", font=("Segoe UI", 13, "bold")).grid(
                row=i, column=0, padx=20, pady=25, sticky="w"
            )
            entries[i].grid(row=i, column=1, padx=20, pady=25, ipady=6)

        Button(
            self.root, text="UPDATE PASSWORD", bg="#27ae60", fg="white",
            font=("Segoe UI", 14, "bold"), bd=0, width=24, height=2,
            cursor="hand2", command=self.save
        ).pack(pady=20)

        self.root.mainloop()


if __name__ == "__main__":
    ChangePassword(1, "Tanish Mahajan")