from tkinter import *
from tkinter import messagebox
from connection import connect


class ChangePassword:

    def db(self):
        return connect()

    def save(self):
        current = self.txt_current.get()
        new = self.txt_new.get()
        confirm = self.txt_confirm.get()

        if current == "" or new == "" or confirm == "":
            messagebox.showerror("Error", "All fields are required")
            return

        if new != confirm:
            messagebox.showerror("Error", "New password and confirm password do not match")
            return

        con = self.db()
        cur = con.cursor()
        try:
            cur.execute(
                "SELECT password FROM `user` WHERE id=%s",
                (self.user_id,)
            )
            row = cur.fetchone()

            if row is None or row[0] != current:
                messagebox.showerror("Error", "Current password is incorrect")
                return

            cur.execute(
                "UPDATE `user` SET password=%s WHERE id=%s",
                (new, self.user_id)
            )
            con.commit()

            messagebox.showinfo("Success", "Password Changed Successfully")
            self.txt_current.delete(0, END)
            self.txt_new.delete(0, END)
            self.txt_confirm.delete(0, END)

        except Exception as e:
            messagebox.showerror("Database Error", str(e))
        finally:
            con.close()

    def on_close(self):
        self.root.destroy()
        if self.parent is not None:
            self.parent.deiconify()
            self.parent.state("zoomed")

    def __init__(self, user_id=None, parent=None):
        self.user_id = user_id
        self.parent = parent

        self.root = Toplevel(parent) if parent is not None else Tk()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.title("Change Password")
        self.root.geometry("450x420")
        self.root.configure(bg="#ecf0f1")
        self.root.resizable(False, False)

        Frame(self.root, bg="#1e3d59", height=80).pack(fill=X)
        Label(
            self.root, text="CHANGE PASSWORD",
            font=("Segoe UI", 18, "bold"), bg="#1e3d59", fg="white"
        ).place(x=100, y=25)

        card = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        card.place(x=35, y=110, width=380, height=280)

        Label(card, text="Current Password", bg="white", font=("Segoe UI", 11, "bold")).place(x=25, y=20)
        self.txt_current = Entry(card, font=("Segoe UI", 11), bd=2, show="*")
        self.txt_current.place(x=25, y=48, width=330)

        Label(card, text="New Password", bg="white", font=("Segoe UI", 11, "bold")).place(x=25, y=88)
        self.txt_new = Entry(card, font=("Segoe UI", 11), bd=2, show="*")
        self.txt_new.place(x=25, y=116, width=330)

        Label(card, text="Confirm New Password", bg="white", font=("Segoe UI", 11, "bold")).place(x=25, y=156)
        self.txt_confirm = Entry(card, font=("Segoe UI", 11), bd=2, show="*")
        self.txt_confirm.place(x=25, y=184, width=330)

        Button(
            card, text="UPDATE PASSWORD", bg="#27ae60", fg="white",
            font=("Segoe UI", 11, "bold"), bd=0, cursor="hand2",
            command=self.save
        ).place(x=25, y=225, width=330, height=38)

        if self.parent is None:
            self.root.mainloop()


if __name__ == "__main__":
    ChangePassword(user_id=1)