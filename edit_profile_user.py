from tkinter import *
from tkinter import messagebox
from connection import connect


class EditProfile:

    def db(self):
        return connect()

    def load_user(self):
        con = self.db()
        cur = con.cursor()
        try:
            cur.execute(
                "SELECT name,email,mobile,gender FROM `user` WHERE id=%s",
                (self.user_id,)
            )
            row = cur.fetchone()
            if row:
                self.txt_name.insert(0, row[0])
                self.txt_email.insert(0, row[1])
                self.txt_mobile.insert(0, row[2])
                self.gender.set(row[3])
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    def save(self):
        name = self.txt_name.get().strip()
        email = self.txt_email.get().strip()
        mobile = self.txt_mobile.get().strip()
        gender = self.gender.get()

        if name == "" or email == "" or mobile == "" or gender == "":
            messagebox.showerror("Error", "All fields are required")
            return

        con = self.db()
        cur = con.cursor()
        try:
            cur.execute(
                """UPDATE `user` SET name=%s, email=%s, mobile=%s, gender=%s
                   WHERE id=%s""",
                (name, email, mobile, gender, self.user_id)
            )
            con.commit()
            messagebox.showinfo("Success", "Profile Updated Successfully")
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
        self.root.title("Edit Profile")
        self.root.geometry("500x520")
        self.root.configure(bg="#ecf0f1")
        self.root.resizable(False, False)

        Frame(self.root, bg="#1e3d59", height=80).pack(fill=X)
        Label(
            self.root, text="EDIT PROFILE",
            font=("Segoe UI", 20, "bold"), bg="#1e3d59", fg="white"
        ).place(x=150, y=22)

        card = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        card.place(x=40, y=110, width=420, height=370)

        Label(card, text="Full Name", bg="white", font=("Segoe UI", 11, "bold")).place(x=30, y=25)
        self.txt_name = Entry(card, font=("Segoe UI", 11), bd=2)
        self.txt_name.place(x=30, y=55, width=360)

        Label(card, text="Email", bg="white", font=("Segoe UI", 11, "bold")).place(x=30, y=95)
        self.txt_email = Entry(card, font=("Segoe UI", 11), bd=2)
        self.txt_email.place(x=30, y=125, width=360)

        Label(card, text="Mobile", bg="white", font=("Segoe UI", 11, "bold")).place(x=30, y=165)
        self.txt_mobile = Entry(card, font=("Segoe UI", 11), bd=2)
        self.txt_mobile.place(x=30, y=195, width=360)

        Label(card, text="Gender", bg="white", font=("Segoe UI", 11, "bold")).place(x=30, y=235)
        self.gender = StringVar()
        gframe = Frame(card, bg="white")
        gframe.place(x=30, y=265)
        Radiobutton(gframe, text="Male", variable=self.gender, value="Male", bg="white").pack(side=LEFT, padx=10)
        Radiobutton(gframe, text="Female", variable=self.gender, value="Female", bg="white").pack(side=LEFT, padx=10)

        Button(
            card, text="SAVE CHANGES", bg="#27ae60", fg="white",
            font=("Segoe UI", 11, "bold"), bd=0, cursor="hand2",
            command=self.save
        ).place(x=30, y=310, width=175, height=40)

        Button(
            card, text="CLOSE", bg="#e74c3c", fg="white",
            font=("Segoe UI", 11, "bold"), bd=0, cursor="hand2",
            command=self.on_close
        ).place(x=215, y=310, width=175, height=40)

        self.load_user()

        if self.parent is None:
            self.root.mainloop()


if __name__ == "__main__":
    EditProfile(user_id=1)