from tkinter import *
from tkinter import ttk, messagebox
from connection import connect

class Menu:

    def db(self):
        return connect()

    def load(self):
        con = self.db()
        cur = con.cursor()
        try:
            cur.execute("SELECT id,name,description,price,category,quantity FROM menu")
            self.tv.delete(*self.tv.get_children())
            for row in cur.fetchall():
                self.tv.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    def validate(self):
        if not self.txt_name.get().strip():
            messagebox.showerror("Error", "Menu Name Required")
            return False
        try:
            float(self.txt_price.get())
            int(self.txt_qty.get())
        except:
            messagebox.showerror("Error", "Price must be numeric and Quantity must be integer")
            return False
        return True

    def save(self):
        if not self.validate():
            return
        con = self.db(); cur = con.cursor()
        try:
            cur.execute("""INSERT INTO menu(name,description,price,category,quantity)
                           VALUES(%s,%s,%s,%s,%s)""",
                        (self.txt_name.get().strip(),
                         self.txt_desc.get("1.0", END).strip(),
                         self.txt_price.get().strip(),
                         self.cmb_category.get().strip(),
                         self.txt_qty.get().strip()))
            con.commit()
            messagebox.showinfo("Success","Menu Added Successfully")
            self.clear(); self.load()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    def update(self):
        if not self.txt_id.get():
            messagebox.showerror("Error","Select Record First"); return
        if not self.validate():
            return
        con=self.db(); cur=con.cursor()
        try:
            cur.execute("""UPDATE menu SET name=%s,description=%s,price=%s,
                        category=%s,quantity=%s WHERE id=%s""",
                        (self.txt_name.get().strip(),
                         self.txt_desc.get("1.0", END).strip(),
                         self.txt_price.get().strip(),
                         self.cmb_category.get().strip(),
                         self.txt_qty.get().strip(),
                         self.txt_id.get()))
            con.commit()
            messagebox.showinfo("Success","Menu Updated Successfully")
            self.clear(); self.load()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    def delete(self):
        if not self.txt_id.get():
            messagebox.showerror("Error","Select Record First"); return
        if not messagebox.askyesno("Confirm","Delete selected menu item?"):
            return
        con=self.db(); cur=con.cursor()
        try:
            cur.execute("DELETE FROM menu WHERE id=%s",(self.txt_id.get(),))
            con.commit()
            messagebox.showinfo("Success","Menu Deleted Successfully")
            self.clear(); self.load()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    def search(self):
        keyword=self.txt_search.get().strip()
        con=self.db(); cur=con.cursor()
        try:
            if keyword:
                cur.execute("""SELECT id,name,description,price,category,quantity
                               FROM menu WHERE name LIKE %s OR category LIKE %s""",
                               ("%"+keyword+"%","%"+keyword+"%"))
            else:
                cur.execute("SELECT id,name,description,price,category,quantity FROM menu")
            self.tv.delete(*self.tv.get_children())
            for row in cur.fetchall():
                self.tv.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    def clear(self):
        self.txt_id.config(state="normal")
        self.txt_id.delete(0,END)
        self.txt_id.config(state="readonly")
        self.txt_name.delete(0,END)
        self.txt_price.delete(0,END)
        self.cmb_category.set("")
        self.txt_qty.delete(0,END)
        self.txt_search.delete(0,END)
        self.txt_desc.delete("1.0",END)

    def select(self,event):
        row=self.tv.focus()
        if row:
            data=self.tv.item(row)["values"]
            if data:
                self.clear()
                self.txt_id.config(state="normal")
                self.txt_id.insert(0,data[0])
                self.txt_id.config(state="readonly")
                self.txt_name.insert(0,data[1])
                self.txt_desc.insert("1.0",data[2])
                self.txt_price.insert(0,data[3])
                self.cmb_category.set(data[4])
                self.txt_qty.insert(0,data[5])

    def __init__(self):
        self.root=Tk()
        self.root.title("College Canteen Management System - Manage Menu")
        self.root.geometry("1400x750")
        self.root.configure(bg="#ecf0f1")
        self.root.resizable(False,False)

        Frame(self.root,bg="#1e3d59",height=90).pack(fill=X)
        Label(self.root,text="COLLEGE CANTEEN MANAGEMENT SYSTEM",
              font=("Segoe UI",26,"bold"),bg="#1e3d59",fg="white").place(x=360,y=20)

        left=Frame(self.root,bg="white",bd=3,relief=RIDGE)
        left.place(x=20,y=110,width=360,height=610)

        Label(left,text="MENU DETAILS",font=("Segoe UI",18,"bold"),
              bg="white",fg="#1e3d59").pack(pady=10)

        fields=[("ID","id"),("Menu Name","name"),("Price","price"),("Category","cat"),("Quantity","qty")]
        for txt,_ in fields:
            Label(left,text=txt,bg="white",font=("Segoe UI",10,"bold")).pack(anchor="w",padx=20)

            if txt=="ID":
                self.txt_id=Entry(left,font=("Segoe UI",11),state="readonly")
                self.txt_id.pack(fill=X,padx=20,pady=5)
            elif txt=="Menu Name":
                self.txt_name=Entry(left,font=("Segoe UI",11))
                self.txt_name.pack(fill=X,padx=20,pady=5)
            elif txt=="Price":
                self.txt_price=Entry(left,font=("Segoe UI",11))
                self.txt_price.pack(fill=X,padx=20,pady=5)
            elif txt=="Category":
                self.cmb_category=ttk.Combobox(left,font=("Segoe UI",11),
                                               values=["Snacks","Drinks","Fast Food","Dessert"])
                self.cmb_category.pack(fill=X,padx=20,pady=5)
            elif txt=="Quantity":
                self.txt_qty=Entry(left,font=("Segoe UI",11))
                self.txt_qty.pack(fill=X,padx=20,pady=5)

        Label(left,text="Description",bg="white",font=("Segoe UI",10,"bold")).pack(anchor="w",padx=20)
        self.txt_desc=Text(left,height=5)
        self.txt_desc.pack(fill=X,padx=20,pady=5)

        Button(left,text="ADD",bg="#27ae60",fg="white",command=self.save).pack(fill=X,padx=20,pady=4)
        Button(left,text="UPDATE",bg="#f39c12",fg="white",command=self.update).pack(fill=X,padx=20,pady=4)
        Button(left,text="DELETE",bg="#e74c3c",fg="white",command=self.delete).pack(fill=X,padx=20,pady=4)
        Button(left,text="CLEAR",bg="#3498db",fg="white",command=self.clear).pack(fill=X,padx=20,pady=4)

        right=Frame(self.root,bg="white",bd=3,relief=RIDGE)
        right.place(x=400,y=110,width=970,height=610)

        Label(right,text="MANAGE MENU",font=("Segoe UI",18,"bold"),
              bg="white",fg="#1e3d59").pack(pady=10)

        sf=Frame(right,bg="white")
        sf.pack(fill=X,padx=15,pady=10)

        Label(sf,text="Search Menu:",bg="white",font=("Segoe UI",11,"bold")).pack(side=LEFT)
        self.txt_search=Entry(sf,font=("Segoe UI",11),width=40)
        self.txt_search.pack(side=LEFT,padx=10)

        Button(sf,text="SEARCH",bg="#2980b9",fg="white",command=self.search).pack(side=LEFT,padx=5)
        Button(sf,text="SHOW ALL",bg="#27ae60",fg="white",command=self.load).pack(side=LEFT,padx=5)

        style=ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview",rowheight=28,font=("Segoe UI",10))
        style.configure("Treeview.Heading",font=("Segoe UI",10,"bold"))

        cols=("id","name","description","price","category","quantity")
        self.tv=ttk.Treeview(right,columns=cols,show="headings")

        for c in cols:
            self.tv.heading(c,text=c.upper())

        self.tv.column("id",width=60,anchor=CENTER)
        self.tv.column("name",width=150)
        self.tv.column("description",width=300)
        self.tv.column("price",width=100,anchor=CENTER)
        self.tv.column("category",width=150,anchor=CENTER)
        self.tv.column("quantity",width=100,anchor=CENTER)

        sy=Scrollbar(right,orient=VERTICAL,command=self.tv.yview)
        sx=Scrollbar(right,orient=HORIZONTAL,command=self.tv.xview)
        self.tv.configure(yscrollcommand=sy.set,xscrollcommand=sx.set)

        self.tv.place(x=10,y=90,width=930,height=460)
        sy.place(x=940,y=90,height=460)
        sx.place(x=10,y=550,width=930)

        self.tv.bind("<ButtonRelease-1>",self.select)
        self.load()
        self.root.mainloop()

if __name__ == "__main__":
    Menu()
