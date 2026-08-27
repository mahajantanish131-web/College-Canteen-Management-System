from tkinter import *
from tkinter import ttk, messagebox
from connection import connect

STATUS_COLORS = {
    "Pending": "#f59e0b",
    "Accepted": "#3b82f6",
    "Preparing": "#8b5cf6",
    "Delivered": "#10b981"
}


class MyOrders:

    def db(self):
        return connect()

    # ================= LOAD ORDERS =================

    def load(self):
        con = self.db()
        cur = con.cursor()
        try:
            cur.execute("""
                SELECT id, order_number, total_amount, status, created_at
                FROM orders
                WHERE user_id=%s
                ORDER BY created_at DESC
            """, (self.user_id,))

            rows = cur.fetchall()

            for widget in self.list_frame.winfo_children():
                widget.destroy()

            if not rows:
                Label(self.list_frame, text="No orders yet 📦\nYour placed orders will show up here",
                      font=("Segoe UI", 13), bg="#f4f6f9", fg="#9ca3af",
                      justify=CENTER).pack(pady=60)

            for order_id, order_number, total, status, created_at in rows:
                self.build_card(order_id, order_number, total, status, created_at)

        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    # ================= BUILD ONE ORDER CARD =================

    def build_card(self, order_id, order_number, total, status, created_at):
        card = Frame(self.list_frame, bg="white",
                     highlightbackground="#e5e7eb", highlightthickness=1)
        card.pack(fill=X, padx=5, pady=8)

        Label(card, text=f"Order #{order_number}", font=("Segoe UI", 12, "bold"),
              bg="white", fg="#1f2937").grid(row=0, column=0, sticky="w", padx=18, pady=(14, 2))

        Label(card, text=str(created_at), font=("Segoe UI", 9),
              bg="white", fg="#9ca3af").grid(row=1, column=0, sticky="w", padx=18, pady=(0, 14))

        color = STATUS_COLORS.get(status, "#6b7280")
        badge = Label(card, text=status.upper(), font=("Segoe UI", 9, "bold"),
                      bg=color, fg="white", padx=12, pady=4)
        badge.grid(row=0, column=1, rowspan=2, padx=15)

        Label(card, text=f"Rs. {total:.2f}", font=("Segoe UI", 13, "bold"),
              bg="white", fg="#1f2937").grid(row=0, column=2, rowspan=2, padx=15)

        Button(card, text="VIEW DETAILS", font=("Segoe UI", 9, "bold"),
               bg="#f4f6f9", fg="#1f2937", bd=0, cursor="hand2",
               command=lambda: self.view_items(order_number, status)
               ).grid(row=0, column=3, rowspan=2, padx=18)

        card.grid_columnconfigure(0, weight=1)

    # ================= VIEW ORDER ITEMS =================

    def view_items(self, order_number, status):
        con = self.db()
        cur = con.cursor()
        try:
            cur.execute("""
                SELECT oi.food_name, oi.price, oi.quantity
                FROM order_items oi
                JOIN orders o ON oi.order_id = o.id
                WHERE o.order_number=%s AND o.user_id=%s
            """, (order_number, self.user_id))

            items = cur.fetchall()
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        finally:
            con.close()

        popup = Toplevel(self.root)
        popup.title(f"Order #{order_number}")
        popup.geometry("420x420")
        popup.configure(bg="#ecf0f1")
        popup.resizable(False, False)
        popup.grab_set()

        Frame(popup, bg="#1e3d59", height=70).pack(fill=X)
        Label(popup, text=f"Order #{order_number}", font=("Segoe UI", 14, "bold"),
              bg="#1e3d59", fg="white").place(x=20, y=15)

        Label(popup, text=status.upper(), font=("Segoe UI", 9, "bold"),
              bg=STATUS_COLORS.get(status, "#6b7280"), fg="white",
              padx=10, pady=2).place(x=20, y=42)

        cols = ("name", "price", "qty", "total")
        tv = ttk.Treeview(popup, columns=cols, show="headings", height=10)
        headers = {"name": "Item", "price": "Price", "qty": "Qty", "total": "Total"}
        for c in cols:
            tv.heading(c, text=headers[c])
            tv.column(c, width=95, anchor=CENTER)
        tv.place(x=20, y=90, width=380, height=280)

        grand_total = 0
        for name, price, qty in items:
            line_total = price * qty
            grand_total += line_total
            tv.insert("", END, values=(name, f"Rs.{price:.2f}", qty, f"Rs.{line_total:.2f}"))

        Label(popup, text=f"Order Total: Rs. {grand_total:.2f}", font=("Segoe UI", 11, "bold"),
              bg="#ecf0f1", fg="#1e3d59").place(x=20, y=380)

    # ================= CLOSE =================

    def on_close(self):
        self.root.destroy()
        if self.parent is not None:
            self.parent.deiconify()
            self.parent.state("zoomed")

    # ================= UI =================

    def __init__(self, user_id=None, user_name="User", parent=None):
        self.user_id = user_id
        self.user_name = user_name
        self.parent = parent

        self.root = Toplevel(parent) if parent is not None else Tk()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.title("College Canteen Management System - My Orders")
        self.root.geometry("800x600")
        self.root.configure(bg="#f4f6f9")
        self.root.resizable(False, False)

        header = Frame(self.root, bg="#1e3d59", height=80)
        header.pack(fill=X)
        header.pack_propagate(False)

        Label(header, text="📦 MY ORDERS", font=("Segoe UI", 22, "bold"),
              bg="#1e3d59", fg="white").pack(side=LEFT, padx=30, pady=20)

        Button(header, text="REFRESH", bg="#e67e22", fg="white",
               font=("Segoe UI", 10, "bold"), bd=0, cursor="hand2",
               command=self.load).pack(side=RIGHT, padx=30)

        # ---- Scrollable order list ----
        outer = Frame(self.root, bg="#f4f6f9")
        outer.place(x=20, y=100, width=760, height=480)

        self.canvas = Canvas(outer, bg="#f4f6f9", highlightthickness=0)
        scrollbar = Scrollbar(outer, orient=VERTICAL, command=self.canvas.yview)
        self.list_frame = Frame(self.canvas, bg="#f4f6f9")

        self.list_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.list_frame, anchor="nw", width=740)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.bind_all("<MouseWheel>", lambda e: self.canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))

        self.canvas.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.load()

        if self.parent is None:
            self.root.mainloop()


if __name__ == "__main__":
    MyOrders(user_id=1, user_name="Test User")