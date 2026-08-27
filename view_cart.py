from tkinter import *
from tkinter import messagebox
from connection import connect
from datetime import datetime


class ViewCart:

    def db(self):
        return connect()

    # ================= LOAD CART =================

    def load(self):
        con = self.db()
        cur = con.cursor()
        try:
            cur.execute("""
                SELECT cart.id, menu.id, menu.name, cart.quantity, cart.price,
                       cart.total, menu.quantity
                FROM cart JOIN menu ON cart.menuId = menu.id
                WHERE cart.userId = %s
                ORDER BY cart.id
            """, (self.user_id,))

            rows = cur.fetchall()

            for widget in self.list_frame.winfo_children():
                widget.destroy()

            if not rows:
                Label(self.list_frame, text="Your cart is empty 🛒\nGo add something tasty!",
                      font=("Segoe UI", 13), bg="#f5f3ff", fg="#9b8fc7",
                      justify=CENTER).pack(pady=60)

            subtotal = 0
            item_count = 0

            for cart_id, menu_id, name, qty, price, total, stock in rows:
                self.build_card(cart_id, menu_id, name, qty, price, total, stock)
                subtotal += total
                item_count += qty

            self.lbl_items_val.config(text=str(item_count))
            self.lbl_total_val.config(text=f"Rs. {subtotal:.2f}")

        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    # ================= BUILD ONE ITEM CARD =================

    def build_card(self, cart_id, menu_id, name, qty, price, total, stock):
        card = Frame(self.list_frame, bg="white",
                     highlightbackground="#e6e1f7", highlightthickness=1)
        card.pack(fill=X, padx=5, pady=6)

        Label(card, text=name, font=("Segoe UI", 13, "bold"),
              bg="white", fg="#2d1b69").grid(row=0, column=0, sticky="w", padx=15, pady=(12, 2))

        Label(card, text=f"Rs. {price:.2f} each", font=("Segoe UI", 9),
              bg="white", fg="#8a7fb0").grid(row=1, column=0, sticky="w", padx=15, pady=(0, 12))

        # ---- quantity stepper ----
        stepper = Frame(card, bg="#f5f3ff")
        stepper.grid(row=0, column=1, rowspan=2, padx=10)

        Button(stepper, text="-", font=("Segoe UI", 11, "bold"), bg="#f5f3ff",
               fg="#6c3483", bd=0, width=3, cursor="hand2",
               command=lambda: self.change_qty(cart_id, qty, -1, price, stock)
               ).pack(side=LEFT)

        Label(stepper, text=str(qty), font=("Segoe UI", 11, "bold"),
              bg="#f5f3ff", fg="#2d1b69", width=3).pack(side=LEFT)

        Button(stepper, text="+", font=("Segoe UI", 11, "bold"), bg="#f5f3ff",
               fg="#6c3483", bd=0, width=3, cursor="hand2",
               command=lambda: self.change_qty(cart_id, qty, 1, price, stock)
               ).pack(side=LEFT)

        Label(card, text=f"Rs. {total:.2f}", font=("Segoe UI", 13, "bold"),
              bg="white", fg="#6c3483", width=10).grid(row=0, column=2, rowspan=2, padx=10)

        Button(card, text="✕", font=("Segoe UI", 10, "bold"), bg="#fdecea",
               fg="#e74c3c", bd=0, width=3, cursor="hand2",
               command=lambda: self.remove_item(cart_id)).grid(
               row=0, column=3, rowspan=2, padx=15)

        card.grid_columnconfigure(0, weight=1)

    # ================= QUANTITY CHANGE =================

    def change_qty(self, cart_id, current_qty, delta, price, stock):
        new_qty = current_qty + delta

        if new_qty <= 0:
            self.remove_item(cart_id)
            return

        if new_qty > stock:
            messagebox.showwarning("Limited Stock", f"Only {stock} available for this item")
            return

        con = self.db()
        cur = con.cursor()
        try:
            new_total = round(price * new_qty, 2)
            cur.execute(
                "UPDATE cart SET quantity=%s, total=%s WHERE id=%s",
                (new_qty, new_total, cart_id)
            )
            con.commit()
            self.load()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    # ================= REMOVE ITEM =================

    def remove_item(self, cart_id):
        con = self.db()
        cur = con.cursor()
        try:
            cur.execute("DELETE FROM cart WHERE id=%s", (cart_id,))
            con.commit()
            self.load()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    # ================= PLACE ORDER =================

    def place_order(self):
        con = self.db()
        cur = con.cursor()
        try:
            cur.execute("""
                SELECT menu.id, menu.name, cart.quantity, cart.price,
                       cart.total, menu.quantity
                FROM cart JOIN menu ON cart.menuId = menu.id
                WHERE cart.userId = %s
            """, (self.user_id,))

            items = cur.fetchall()

            if not items:
                messagebox.showerror("Error", "Your cart is empty")
                return

            # re-check stock right before placing the order, in case it changed
            for menu_id, name, qty, price, total, stock in items:
                if qty > stock:
                    messagebox.showerror(
                        "Out of Stock",
                        f"Only {stock} of '{name}' left. Please update your cart."
                    )
                    self.load()
                    return

            grand_total = sum(row[4] for row in items)

            confirm = messagebox.askyesno(
                "Confirm Order",
                f"Place this order for Rs. {grand_total:.2f}?"
            )
            if not confirm:
                return

            order_number = datetime.now().strftime("%Y%m%d%H%M%S")

            cur.execute("""
                INSERT INTO orders (order_number, user_id, total_amount)
                VALUES (%s, %s, %s)
            """, (order_number, self.user_id, grand_total))

            order_id = cur.lastrowid

            for menu_id, name, qty, price, total, stock in items:
                cur.execute("""
                    INSERT INTO order_items (order_id, food_name, price, quantity)
                    VALUES (%s, %s, %s, %s)
                """, (order_id, name, price, qty))

                cur.execute(
                    "UPDATE menu SET quantity = quantity - %s WHERE id=%s",
                    (qty, menu_id)
                )

            cur.execute("DELETE FROM cart WHERE userId=%s", (self.user_id,))
            con.commit()

            messagebox.showinfo(
                "Order Placed 🎉",
                f"Order No: {order_number}\nTotal Paid: Rs. {grand_total:.2f}\n"
                f"Status: Pending"
            )

            self.load()

        except Exception as e:
            con.rollback()
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    # ================= SCROLL SUPPORT =================

    def on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    # ================= CLOSE =================

    def on_close(self):
        self.canvas.unbind_all("<MouseWheel>")
        self.root.destroy()
        if self.parent is not None:
            self.parent.deiconify()

    # ================= UI =================

    def __init__(self, user_id=None, user_name="User", parent=None):
        self.user_id = user_id
        self.user_name = user_name
        self.parent = parent

        self.root = Toplevel(parent) if parent is not None else Tk()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.title("College Canteen Management System - My Cart")
        self.root.geometry("1100x650")
        self.root.configure(bg="#f5f3ff")
        self.root.resizable(False, False)

        # ---- HEADER ----
        header = Frame(self.root, bg="#2d1b69", height=90)
        header.pack(fill=X)
        header.pack_propagate(False)

        Label(header, text="🛒 MY CART", font=("Segoe UI", 24, "bold"),
              bg="#2d1b69", fg="white").pack(side=LEFT, padx=30, pady=25)

        Label(header, text=self.user_name, font=("Segoe UI", 11),
              bg="#2d1b69", fg="#c9bcf0").pack(side=RIGHT, padx=30)

        # ---- LEFT: SCROLLABLE ITEM LIST ----
        left = Frame(self.root, bg="#f5f3ff")
        left.place(x=30, y=110, width=650, height=500)

        Label(left, text="Items in your cart", font=("Segoe UI", 13, "bold"),
              bg="#f5f3ff", fg="#2d1b69").pack(anchor="w", pady=(0, 10))

        self.canvas = Canvas(left, bg="#f5f3ff", highlightthickness=0)
        scrollbar = Scrollbar(left, orient=VERTICAL, command=self.canvas.yview)
        self.list_frame = Frame(self.canvas, bg="#f5f3ff")

        self.list_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.list_frame, anchor="nw", width=630)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)

        self.canvas.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar.pack(side=RIGHT, fill=Y)

        # ---- RIGHT: ORDER SUMMARY CARD (Zomato-style bill breakdown) ----
        summary = Frame(self.root, bg="white", highlightbackground="#e6e1f7",
                         highlightthickness=1)
        summary.place(x=710, y=110, width=360, height=320)

        Label(summary, text="ORDER SUMMARY", font=("Segoe UI", 14, "bold"),
              bg="white", fg="#2d1b69").pack(anchor="w", padx=25, pady=(25, 15))

        def summary_row(label_text, initial="Rs. 0.00", bold=False):
            row = Frame(summary, bg="white")
            row.pack(fill=X, padx=25, pady=6)
            Label(row, text=label_text, font=("Segoe UI", 11, "bold" if bold else "normal"),
                  bg="white", fg="#2d1b69" if bold else "#7f7398").pack(side=LEFT)
            val = Label(row, text=initial, font=("Segoe UI", 11, "bold" if bold else "normal"),
                        bg="white", fg="#2d1b69")
            val.pack(side=RIGHT)
            return val

        self.lbl_items_val = summary_row("Total Items", "0")

        Frame(summary, bg="#e6e1f7", height=1).pack(fill=X, padx=25, pady=12)

        row_total = Frame(summary, bg="white")
        row_total.pack(fill=X, padx=25)
        Label(row_total, text="To Pay", font=("Segoe UI", 14, "bold"), bg="white",
              fg="#2d1b69").pack(side=LEFT)
        self.lbl_total_val = Label(row_total, text="Rs. 0.00", font=("Segoe UI", 17, "bold"),
                                    bg="white", fg="#e67e22")
        self.lbl_total_val.pack(side=RIGHT)

        Button(summary, text="PLACE ORDER", bg="#e67e22", fg="white",
               font=("Segoe UI", 12, "bold"), bd=0, cursor="hand2",
               activebackground="#d35400", activeforeground="white",
               command=self.place_order).place(x=25, y=220, width=310, height=48)

        Button(summary, text="REFRESH CART", bg="#f5f3ff", fg="#6c3483",
               font=("Segoe UI", 10, "bold"), bd=0, cursor="hand2",
               command=self.load).place(x=25, y=275, width=310, height=35)

        self.load()

        if self.parent is None:
            self.root.mainloop()


if __name__ == "__main__":
    ViewCart(user_id=1, user_name="Test User")