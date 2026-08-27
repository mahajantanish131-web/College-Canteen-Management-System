from tkinter import *
from tkinter import ttk, messagebox
from connection import connect

class ViewMenu:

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

    def search(self):
        keyword = self.txt_search.get().strip()
        category = self.cmb_category.get().strip()
        con = self.db()
        cur = con.cursor()
        try:
            query = "SELECT id,name,description,price,category,quantity FROM menu WHERE 1=1"
            params = []

            if keyword:
                query += " AND (name LIKE %s OR description LIKE %s)"
                params.extend(["%" + keyword + "%", "%" + keyword + "%"])

            if category and category != "All":
                query += " AND category = %s"
                params.append(category)

            cur.execute(query, tuple(params))
            self.tv.delete(*self.tv.get_children())
            for row in cur.fetchall():
                self.tv.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    def clear_search(self):
        self.txt_search.delete(0, END)
        self.cmb_category.set("All")
        self.load()

    def select(self, event):
        row = self.tv.focus()
        if row:
            data = self.tv.item(row)["values"]
            if data:
                self.selected_item = data
                self.lbl_name_val.config(text=data[1])
                self.lbl_desc_val.config(text=data[2])
                self.lbl_price_val.config(text=f"Rs. {data[3]}")
                self.lbl_cat_val.config(text=data[4])
                self.lbl_qty_val.config(text=data[5])

    def open_cart_popup(self):
        if not self.selected_item:
            messagebox.showerror("Error", "Please select a menu item first")
            return

        item_id = self.selected_item[0]
        item_name = self.selected_item[1]
        price = float(self.selected_item[3])
        available_qty = self.selected_item[5]

        POPUP_W, POPUP_H = 440, 560

        popup = Toplevel(self.root)
        popup.title("Add to Cart")
        popup.configure(bg="#ecf0f1")
        popup.resizable(False, False)
        popup.grab_set()

        # Center the popup relative to the main window
        self.root.update_idletasks()
        rx = self.root.winfo_x()
        ry = self.root.winfo_y()
        rw = self.root.winfo_width()
        rh = self.root.winfo_height()
        px = rx + (rw // 2) - (POPUP_W // 2)
        py = ry + (rh // 2) - (POPUP_H // 2)
        popup.geometry(f"{POPUP_W}x{POPUP_H}+{px}+{py}")

        # ---- Header ----
        header = Frame(popup, bg="#1e3d59", height=80)
        header.pack(fill=X)
        header.pack_propagate(False)

        Label(header, text="ADD TO CART", font=("Segoe UI", 18, "bold"),
              bg="#1e3d59", fg="white").pack(pady=(16, 0))
        Label(header, text="Confirm the item and quantity", font=("Segoe UI", 9),
              bg="#1e3d59", fg="#a9c1d9").pack()

        # ---- Card body ----
        card = Frame(popup, bg="white", bd=0)
        card.place(x=25, y=100, width=POPUP_W - 50, height=POPUP_H - 130)

        # Item name banner
        Label(card, text=item_name, font=("Segoe UI", 15, "bold"),
              bg="white", fg="#1e3d59", wraplength=340, justify=LEFT).pack(anchor="w", padx=25, pady=(20, 2))
        Label(card, text=f"Item ID: {item_id}   |   {available_qty} in stock",
              font=("Segoe UI", 9), bg="white", fg="#95a5a6").pack(anchor="w", padx=25, pady=(0, 15))

        Frame(card, bg="#ecf0f1", height=1).pack(fill=X, padx=25)

        # Price row
        price_row = Frame(card, bg="white")
        price_row.pack(fill=X, padx=25, pady=(18, 8))
        Label(price_row, text="Price per unit", font=("Segoe UI", 10),
              bg="white", fg="#7f8c8d").pack(side=LEFT)
        Label(price_row, text=f"Rs. {price:.2f}", font=("Segoe UI", 11, "bold"),
              bg="white", fg="#1e3d59").pack(side=RIGHT)

        # Quantity row with +/- stepper
        qty_row = Frame(card, bg="white")
        qty_row.pack(fill=X, padx=25, pady=12)
        Label(qty_row, text="Quantity", font=("Segoe UI", 10, "bold"),
              bg="white", fg="#2c3e50").pack(side=LEFT)

        stepper = Frame(qty_row, bg="white")
        stepper.pack(side=RIGHT)

        txt_qty = Entry(stepper, font=("Segoe UI", 12, "bold"), width=4,
                         justify=CENTER, bd=1, relief=SOLID)
        txt_qty.insert(0, "1")

        def change_qty(delta):
            try:
                qty = int(txt_qty.get().strip())
            except:
                qty = 1
            qty = max(1, qty + delta)
            txt_qty.delete(0, END)
            txt_qty.insert(0, str(qty))
            update_total()

        Button(stepper, text="-", font=("Segoe UI", 12, "bold"), bg="#ecf0f1",
               fg="#1e3d59", bd=0, width=3, command=lambda: change_qty(-1)).pack(side=LEFT, padx=(0, 6))
        txt_qty.pack(side=LEFT)
        Button(stepper, text="+", font=("Segoe UI", 12, "bold"), bg="#ecf0f1",
               fg="#1e3d59", bd=0, width=3, command=lambda: change_qty(1)).pack(side=LEFT, padx=(6, 0))

        Frame(card, bg="#ecf0f1", height=1).pack(fill=X, padx=25, pady=(10, 0))

        # Total highlight box
        total_box = Frame(card, bg="#eafaf1", bd=0)
        total_box.pack(fill=X, padx=25, pady=(20, 10))

        Label(total_box, text="TOTAL AMOUNT", font=("Segoe UI", 9, "bold"),
              bg="#eafaf1", fg="#27ae60").pack(anchor="w", padx=15, pady=(10, 0))
        lbl_total = Label(total_box, text=f"Rs. {price:.2f}", font=("Segoe UI", 22, "bold"),
                           bg="#eafaf1", fg="#1e8449")
        lbl_total.pack(anchor="w", padx=15, pady=(0, 12))

        def update_total(event=None):
            try:
                qty = int(txt_qty.get().strip())
                if qty <= 0:
                    raise ValueError
                total = price * qty
                lbl_total.config(text=f"Rs. {total:.2f}", fg="#1e8449")
            except:
                lbl_total.config(text="Invalid quantity", fg="#e74c3c")

        txt_qty.bind("<KeyRelease>", update_total)

        def confirm():
            try:
                qty = int(txt_qty.get().strip())
                if qty <= 0:
                    raise ValueError
            except:
                messagebox.showerror("Error", "Quantity must be a positive whole number")
                return

            if qty > available_qty:
                messagebox.showerror("Error", f"Only {available_qty} item(s) available in stock")
                return

            total = price * qty

            con = self.db()
            cur = con.cursor()
            try:
                cur.execute("""INSERT INTO cart(menuId,quantity,price,total,userId)
                               VALUES(%s,%s,%s,%s,%s)""",
                            (item_id, qty, price, total, self.user_id))
                con.commit()
                messagebox.showinfo("Success", f"{item_name} added to cart")
                popup.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                con.close()

        # ---- Buttons ----
        btn_frame = Frame(card, bg="white")
        btn_frame.pack(fill=X, padx=25, pady=(15, 0), side=BOTTOM)

        Button(btn_frame, text="CONFIRM ADD TO CART", bg="#e67e22", fg="white",
               font=("Segoe UI", 11, "bold"), bd=0, cursor="hand2",
               activebackground="#d35400", activeforeground="white",
               command=confirm).pack(fill=X, ipady=8, pady=(0, 8))
        Button(btn_frame, text="CANCEL", bg="#ecf0f1", fg="#7f8c8d",
               font=("Segoe UI", 10, "bold"), bd=0, cursor="hand2",
               activebackground="#dfe6e9", command=popup.destroy).pack(fill=X, ipady=6)

    def on_close(self):
        self.root.destroy()
        if self.parent is not None:
            self.parent.deiconify()
            self.parent.state("zoomed")

    def __init__(self, user_id=None, user_name="User", parent=None):
        self.user_id = user_id
        self.user_name = user_name
        self.selected_item = None
        self.parent = parent

        self.root = Toplevel(parent) if parent is not None else Tk()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.title("College Canteen Management System - View Menu")
        self.root.geometry("1400x750")
        self.root.configure(bg="#ecf0f1")
        self.root.resizable(False, False)

        Frame(self.root, bg="#1e3d59", height=90).pack(fill=X)
        Label(self.root, text="COLLEGE CANTEEN MANAGEMENT SYSTEM",
              font=("Segoe UI", 26, "bold"), bg="#1e3d59", fg="white").place(x=360, y=20)

        # Left panel - item details + add to cart
        left = Frame(self.root, bg="white", bd=3, relief=RIDGE)
        left.place(x=20, y=110, width=360, height=610)

        Label(left, text="ITEM DETAILS", font=("Segoe UI", 18, "bold"),
              bg="white", fg="#1e3d59").pack(pady=10)

        details = [
            ("Name", "lbl_name_val"),
            ("Description", "lbl_desc_val"),
            ("Price", "lbl_price_val"),
            ("Category", "lbl_cat_val"),
            ("Quantity Available", "lbl_qty_val"),
        ]

        for txt, attr in details:
            Label(left, text=txt, bg="white", font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=20, pady=(8, 0))
            val_label = Label(left, text="-", bg="#f4f6f7", font=("Segoe UI", 11),
                               anchor="w", justify=LEFT, wraplength=300, bd=1, relief=SOLID)
            val_label.pack(fill=X, padx=20, pady=4, ipady=6)
            setattr(self, attr, val_label)

        Button(left, text="ADD TO CART", bg="#e67e22", fg="white",
               font=("Segoe UI", 12, "bold"), command=self.open_cart_popup).pack(fill=X, padx=20, pady=(20, 4))

        Button(left, text="REFRESH MENU", bg="#27ae60", fg="white",
               font=("Segoe UI", 10, "bold"), command=self.load).pack(fill=X, padx=20, pady=4)

        # Right panel - menu list
        right = Frame(self.root, bg="white", bd=3, relief=RIDGE)
        right.place(x=400, y=110, width=970, height=610)

        Label(right, text="VIEW MENU", font=("Segoe UI", 18, "bold"),
              bg="white", fg="#1e3d59").pack(pady=10)

        sf = Frame(right, bg="white")
        sf.pack(fill=X, padx=15, pady=10)

        Label(sf, text="Search:", bg="white", font=("Segoe UI", 11, "bold")).pack(side=LEFT)
        self.txt_search = Entry(sf, font=("Segoe UI", 11), width=30)
        self.txt_search.pack(side=LEFT, padx=10)

        Label(sf, text="Category:", bg="white", font=("Segoe UI", 11, "bold")).pack(side=LEFT, padx=(10, 0))
        self.cmb_category = ttk.Combobox(sf, font=("Segoe UI", 11), width=15, state="readonly",
                                          values=["All", "Snacks", "Drinks", "Fast Food", "Dessert"])
        self.cmb_category.set("All")
        self.cmb_category.pack(side=LEFT, padx=10)

        Button(sf, text="SEARCH", bg="#2980b9", fg="white", command=self.search).pack(side=LEFT, padx=5)
        Button(sf, text="SHOW ALL", bg="#27ae60", fg="white", command=self.clear_search).pack(side=LEFT, padx=5)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

        cols = ("id", "name", "description", "price", "category", "quantity")
        self.tv = ttk.Treeview(right, columns=cols, show="headings")

        for c in cols:
            self.tv.heading(c, text=c.upper())

        self.tv.column("id", width=60, anchor=CENTER)
        self.tv.column("name", width=150)
        self.tv.column("description", width=300)
        self.tv.column("price", width=100, anchor=CENTER)
        self.tv.column("category", width=150, anchor=CENTER)
        self.tv.column("quantity", width=100, anchor=CENTER)

        sy = Scrollbar(right, orient=VERTICAL, command=self.tv.yview)
        sx = Scrollbar(right, orient=HORIZONTAL, command=self.tv.xview)
        self.tv.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)

        self.tv.place(x=10, y=90, width=930, height=460)
        sy.place(x=940, y=90, height=460)
        sx.place(x=10, y=550, width=930)

        self.tv.bind("<ButtonRelease-1>", self.select)
        self.load()

        if self.parent is None:
            self.root.mainloop()

if __name__ == "__main__":
    ViewMenu(user_id=1, user_name="Test User")