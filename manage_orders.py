"""
manage_orders.py
=========================================================
ADMIN — Orders Management
- List every order placed by every user
- Search by order number / customer / status
- View line-item details + update order status
- Generate a printable HTML invoice for any order
=========================================================
"""

import os
import webbrowser
from tkinter import *
from tkinter import ttk, messagebox
from connection import connect
import theme as t


class Orders:

    def db(self):
        return connect()

    # ================= LOAD ALL ORDERS =================

    def load(self):
        con = self.db()
        cur = con.cursor()
        try:
            cur.execute("""
                SELECT o.id, o.order_number, u.name, o.total_amount, o.status, o.created_at
                FROM orders o JOIN `user` u ON o.user_id = u.id
                ORDER BY o.created_at DESC
            """)
            self.tv.delete(*self.tv.get_children())
            for row in cur.fetchall():
                self.tv.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    # ================= SEARCH =================

    def search(self):
        keyword = self.txt_search.get().strip()
        if keyword == "":
            self.load()
            return

        con = self.db()
        cur = con.cursor()
        try:
            cur.execute("""
                SELECT o.id, o.order_number, u.name, o.total_amount, o.status, o.created_at
                FROM orders o JOIN `user` u ON o.user_id = u.id
                WHERE o.order_number LIKE %s OR u.name LIKE %s OR o.status LIKE %s
                ORDER BY o.created_at DESC
            """, ("%" + keyword + "%", "%" + keyword + "%", "%" + keyword + "%"))
            self.tv.delete(*self.tv.get_children())
            for row in cur.fetchall():
                self.tv.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    # ================= UPDATE STATUS =================

    def update_status(self, order_id, user_name, lbl_status):
        new_status = self.cmb_popup_status.get()

        if new_status == "":
            messagebox.showerror("Error", "Select a Status")
            return

        con = self.db()
        cur = con.cursor()
        try:
            cur.execute(
                "UPDATE orders SET status=%s WHERE id=%s",
                (new_status, order_id)
            )
            con.commit()
            messagebox.showinfo("Success", "Order Status Updated")
            lbl_status.config(text=f"👤 {user_name}  |  Status: {new_status}")
            self.load()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            con.close()

    # ================= VIEW ORDER ITEMS =================

    def view_details(self):
        row = self.tv.focus()
        if not row:
            messagebox.showerror("Error", "Please Select an Order First")
            return

        order_id, order_number, user_name, total, status, created_at = self.tv.item(row)["values"]
        total = float(total)

        con = self.db()
        cur = con.cursor()
        try:
            cur.execute(
                "SELECT food_name, price, quantity FROM order_items WHERE order_id=%s",
                (order_id,)
            )
            items = cur.fetchall()
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        finally:
            con.close()

        popup = Toplevel(self.root)
        popup.title(f"Order #{order_number}")
        popup.geometry("460x560")
        popup.configure(bg=t.BG)
        popup.resizable(False, False)
        popup.grab_set()

        t.gradient_header(popup, height=75, icon="🧾", title=f"Order #{order_number}")

        color = t.STATUS_COLORS.get(status, t.TEXT_MUTED)
        lbl_status = Label(popup, text=f"👤 {user_name}  |  Status: {status}",
                            font=t.F_SUB, bg=t.BG, fg=t.TEXT_MUTED)
        lbl_status.place(x=24, y=88)

        card = t.rounded_card(popup)
        card.place(x=20, y=118, width=420, height=280)

        cols = ("name", "price", "qty", "total")
        t.style_treeview()
        tv = ttk.Treeview(card, columns=cols, show="headings", height=9)
        headers = {"name": "Item", "price": "Price", "qty": "Qty", "total": "Total"}
        for c in cols:
            tv.heading(c, text=headers[c])
            tv.column(c, width=100, anchor=CENTER)
        tv.pack(fill=BOTH, expand=True, padx=6, pady=6)

        for name, price, qty in items:
            price = float(price)
            qty = int(qty)
            tv.insert("", END, values=(name, f"Rs.{price:.2f}", qty, f"Rs.{price * qty:.2f}"))

        Label(popup, text=f"💰 Order Total: Rs. {total:.2f}", font=("Segoe UI", 13, "bold"),
              bg=t.BG, fg=t.TEXT_DARK).place(x=22, y=408)

        Frame(popup, bg=t.BORDER, height=1).place(x=20, y=440, width=420)

        Label(popup, text="🔄 Update Status", font=t.F_LABEL,
              bg=t.BG, fg=t.TEXT_DARK).place(x=20, y=452)

        self.cmb_popup_status = ttk.Combobox(
            popup, font=("Segoe UI", 10), width=15, state="readonly",
            values=["Pending", "Accepted", "Preparing", "Delivered"]
        )
        self.cmb_popup_status.set(status)
        self.cmb_popup_status.place(x=170, y=452)

        t.styled_button(
            popup, "UPDATE", t.WARNING, width=12, height=1, font=("Segoe UI", 10, "bold"),
            command=lambda: self.update_status(order_id, user_name, lbl_status)
        ).place(x=320, y=449, width=120, height=30)

        t.styled_button(
            popup, "CLOSE", t.TEXT_SOFT, width=12, height=1, font=("Segoe UI", 10, "bold"),
            command=popup.destroy
        ).place(x=20, y=500, width=420, height=36)

    # ================= GENERATE INVOICE =================

    def generate_invoice(self):

        row = self.tv.focus()

        if not row:
            messagebox.showerror("Error", "Please Select an Order First")
            return

        values = self.tv.item(row)["values"]

        order_id = values[0]
        order_number = values[1]
        grand_total = values[3]
        order_date = values[5]

        con = self.db()
        cur = con.cursor()

        try:
            cur.execute("""
                SELECT u.name, u.email, u.mobile
                FROM orders o
                JOIN `user` u ON o.user_id = u.id
                WHERE o.id=%s
            """, (order_id,))
            customer = cur.fetchone()

            cur.execute("""
                SELECT food_name, quantity, price
                FROM order_items
                WHERE order_id=%s
            """, (order_id,))
            products = cur.fetchall()

        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

        finally:
            con.close()

        rows = ""
        sr = 1

        for item in products:
            name = item[0]
            qty = int(item[1])
            price = float(item[2])
            total = qty * price

            rows += f"""
            <tr>
                <td>{sr}</td>
                <td>{name}</td>
                <td align='center'>{qty}</td>
                <td align='right'>Rs. {price:.2f}</td>
                <td align='right'>Rs. {total:.2f}</td>
            </tr>
            """
            sr += 1

        html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Invoice #{order_number}</title>
<style>
body {{
    font-family: 'Segoe UI', Arial, sans-serif;
    background:#f2f2f2;
}}
.invoice {{
    width:900px;
    margin:30px auto;
    background:white;
    padding:30px;
    border-radius:10px;
    box-shadow:0 0 15px rgba(0,0,0,.15);
}}
.header {{
    display:flex;
    justify-content:space-between;
    border-bottom:3px solid #ff6b35;
    padding-bottom:15px;
}}
table {{
    width:100%;
    border-collapse:collapse;
    margin-top:20px;
}}
th {{
    background:#ff6b35;
    color:white;
    padding:10px;
}}
td {{
    padding:10px;
    border:1px solid #ddd;
}}
.grand {{
    background:#22c55e;
    color:white;
    font-weight:bold;
}}
button {{
    padding:10px 25px;
    margin-top:20px;
    background:#ff6b35;
    color:white;
    border:none;
    border-radius:6px;
    cursor:pointer;
    font-size:14px;
}}
@media print {{
    button {{ display:none; }}
    .invoice {{ width:100%; margin:0; box-shadow:none; }}
}}
</style>
</head>
<body>
<div class="invoice">

    <div class="header">
        <div>
            <h2>🍽 College Canteen Management System</h2>
            <p>Invoice Generated</p>
        </div>
        <div>
            <h1>INVOICE</h1>
            <p>Order No : {order_number}</p>
            <p>Date : {order_date}</p>
        </div>
    </div>

    <br>
    <h3>Customer Details</h3>
    <p>
        <b>Name :</b> {customer[0]}<br>
        <b>Email :</b> {customer[1]}<br>
        <b>Mobile :</b> {customer[2]}
    </p>
    <br>

    <table>
        <tr>
            <th>#</th>
            <th>Food Item</th>
            <th>Qty</th>
            <th>Price</th>
            <th>Total</th>
        </tr>
        {rows}
        <tr>
            <td colspan="4" align="right"><b>Grand Total</b></td>
            <td class="grand">Rs. {grand_total}</td>
        </tr>
    </table>

    <center>
        <button onclick="window.print()">🖨 Print Invoice</button>
    </center>

</div>
</body>
</html>
"""

        filename = f"invoice_{order_number}.html"

        with open(filename, "w", encoding="utf-8") as file:
            file.write(html)

        webbrowser.open("file://" + os.path.realpath(filename))

        messagebox.showinfo("Success", "Invoice Generated Successfully")

    # ================= UI =================

    def __init__(self):
        self.root = Tk()
        self.root.title("College Canteen Management System - Orders Management")
        self.root.geometry("1300x720")
        self.root.configure(bg=t.BG)
        self.root.resizable(False, False)

        t.gradient_header(self.root, height=90, icon="📦", title="Orders Management",
                           subtitle="Track, update and invoice every order in one place")

        # ---- Toolbar card ----
        toolbar = t.rounded_card(self.root)
        toolbar.place(x=20, y=105, width=1260, height=60)

        Label(toolbar, text="🔍 Search", bg=t.CARD, font=t.F_LABEL,
              fg=t.TEXT_DARK).pack(side=LEFT, padx=(15, 5), pady=12)
        self.txt_search = t.styled_entry(toolbar, width=25)
        self.txt_search.pack(side=LEFT, padx=5, pady=12, ipady=4)

        t.styled_button(toolbar, "SEARCH", t.INFO_BLUE, width=10, height=1,
                         font=("Segoe UI", 9, "bold"), command=self.search).pack(side=LEFT, padx=5, pady=10)
        t.styled_button(toolbar, "SHOW ALL", t.SUCCESS, width=10, height=1,
                         font=("Segoe UI", 9, "bold"), command=self.load).pack(side=LEFT, padx=5, pady=10)
        t.styled_button(toolbar, "VIEW DETAILS", t.PURPLE, width=14, height=1, icon="📄",
                         font=("Segoe UI", 9, "bold"), command=self.view_details).pack(side=LEFT, padx=(20, 5), pady=10)
        t.styled_button(toolbar, "GENERATE INVOICE", t.PRIMARY, width=17, height=1, icon="🧾",
                         font=("Segoe UI", 9, "bold"), command=self.generate_invoice).pack(side=LEFT, padx=5, pady=10)

        # ---- Orders table card ----
        table_card = t.rounded_card(self.root)
        table_card.place(x=20, y=180, width=1260, height=500)

        t.style_treeview()
        cols = ("id", "order_number", "user", "total", "status", "date")
        headers = {"id": "ID", "order_number": "ORDER NO", "user": "CUSTOMER",
                   "total": "TOTAL (Rs.)", "status": "STATUS", "date": "PLACED ON"}

        self.tv = ttk.Treeview(table_card, columns=cols, show="headings")
        for c in cols:
            self.tv.heading(c, text=headers[c])
            self.tv.column(c, width=200, anchor=CENTER)

        scrollbar = Scrollbar(table_card, orient=VERTICAL, command=self.tv.yview)
        self.tv.configure(yscrollcommand=scrollbar.set)

        self.tv.pack(side=LEFT, fill=BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=RIGHT, fill=Y, pady=10)

        self.tv.bind("<Double-1>", lambda e: self.view_details())

        self.load()
        self.root.mainloop()


if __name__ == "__main__":
    Orders()