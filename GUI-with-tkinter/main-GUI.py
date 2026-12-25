import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root", passwd="root")
cursor = con.cursor()
cursor.execute("DROP DATABASE IF EXISTS ecom_db;")
cursor.execute("CREATE DATABASE ecom_db;")
cursor.execute("USE ecom_db;")
cursor.execute("""CREATE TABLE users( 
                   id INT AUTO_INCREMENT PRIMARY KEY, 
                   username VARCHAR(255), 
                   password VARCHAR(255));""")
cursor.execute("""CREATE TABLE sudo( 
                   id INT AUTO_INCREMENT PRIMARY KEY, 
                   sudo_username VARCHAR(255), 
                   sudo_password VARCHAR(255));""")
query = "INSERT INTO sudo (sudo_username, sudo_password) VALUES (%s, %s)"
cursor.execute(query, ("sudo", "sudo"))
cursor.execute("""CREATE TABLE items(
                   product_id INT AUTO_INCREMENT PRIMARY KEY,
                   name VARCHAR(100) NOT NULL,
                   quantity INT NOT NULL,
                   price DECIMAL(10,2) NOT NULL);""")
cursor.execute("""CREATE TABLE cart(
                   cart_id INT AUTO_INCREMENT PRIMARY KEY,
                   user_id INT NOT NULL,
                   product_id INT,
                   name VARCHAR(100) NOT NULL,
                   quantity INT NOT NULL,
                   price DECIMAL(10,2) NOT NULL,
                   FOREIGN KEY (user_id) REFERENCES users(id),
                   FOREIGN KEY (product_id) REFERENCES items(product_id));""")
preset_items = [("Wireless Mouse", 50, 799.00),
                ("Mechanical Keyboard", 25, 2499.00),
                ("Bluetooth Speaker", 35, 1599.00),
                ("Coffee Mug", 70, 349.00),
                ("Power Bank", 35, 1499.00),
                ("Full HD Monitor", 15, 8500.00)]
for i in preset_items:
    query = "INSERT INTO items (name, quantity, price) VALUES (%s, %s, %s)"
    cursor.execute(query, i)
con.commit()

# --- Modern Dark Mode Theme Palette ---
BG_DARK = "#12121a"
BG_CARD = "#1e1e2e"
BG_INPUT = "#2a2a3c"
BG_ROW_ALT = "#242436"
FG_TEXT = "#f1f5f9"
FG_MUTED = "#94a3b8"
ACCENT_BLUE = "#3b82f6"
ACCENT_BLUE_HOVER = "#2563eb"
ACCENT_GREEN = "#10b981"
ACCENT_GREEN_HOVER = "#059669"
ACCENT_RED = "#ef4444"
ACCENT_RED_HOVER = "#dc2626"
ACCENT_PURPLE = "#8b5cf6"
ACCENT_PURPLE_HOVER = "#7c3aed"
BORDER_COLOR = "#334155"

FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_SUBTITLE = ("Segoe UI", 10)
FONT_LABEL = ("Segoe UI", 10)
FONT_BUTTON = ("Segoe UI", 10, "bold")
FONT_ENTRY = ("Segoe UI", 10)

root = None
open_inv_refreshers = []
open_cart_refreshers = []


def refresh_open_tables():
    for win, fn in list(open_inv_refreshers):
        if win.winfo_exists():
            fn()
        else:
            open_inv_refreshers.remove((win, fn))
    for win, fn in list(open_cart_refreshers):
        if win.winfo_exists():
            fn()
        else:
            open_cart_refreshers.remove((win, fn))


def configure_dark_styles():
    style = ttk.Style()
    style.theme_use("clam")
    style.configure(
        "Dark.Treeview",
        background=BG_CARD,
        foreground=FG_TEXT,
        fieldbackground=BG_CARD,
        rowheight=28,
        bordercolor=BORDER_COLOR,
        borderwidth=1,
        font=("Segoe UI", 10),
    )
    style.configure(
        "Dark.Treeview.Heading",
        background="#28283d",
        foreground=FG_TEXT,
        relief="flat",
        font=("Segoe UI", 10, "bold"),
        padding=(6, 6),
    )
    style.map(
        "Dark.Treeview",
        background=[("selected", ACCENT_BLUE)],
        foreground=[("selected", "#ffffff")],
    )
    style.map(
        "Dark.Treeview.Heading",
        background=[("active", "#34344e")],
    )
    style.configure(
        "Dark.Vertical.TScrollbar",
        background=BG_INPUT,
        troughcolor=BG_DARK,
        bordercolor=BG_DARK,
        arrowcolor=FG_TEXT,
    )


def center_window(win, width, height):
    win.update_idletasks()
    x = (win.winfo_screenwidth() // 2) - (width // 2)
    y = (win.winfo_screenheight() // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")


def make_button(parent, text, command, bg=ACCENT_BLUE, active_bg=ACCENT_BLUE_HOVER, width=26):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg="#ffffff",
        activebackground=active_bg,
        activeforeground="#ffffff",
        font=FONT_BUTTON,
        relief="flat",
        bd=0,
        cursor="hand2",
        width=width,
        pady=8,
    )


def make_entry(parent, show=None, width=28):
    return tk.Entry(
        parent,
        bg=BG_INPUT,
        fg=FG_TEXT,
        insertbackground=FG_TEXT,
        font=FONT_ENTRY,
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=BORDER_COLOR,
        highlightcolor=ACCENT_BLUE,
        width=width,
        show=show,
    )


def exit_program():
    cursor.execute("DROP DATABASE ecom_db;")
    cursor.close()
    con.close()
    if root is not None:
        root.destroy()
    raise SystemExit()


def welcome():
    global root
    root = tk.Tk()
    root.title("E-Commerce App - Welcome")
    root.configure(bg=BG_DARK)
    root.resizable(False, False)
    configure_dark_styles()
    center_window(root, 400, 380)
    root.protocol("WM_DELETE_WINDOW", exit_program)

    card = tk.Frame(root, bg=BG_CARD, padx=32, pady=28, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=20, pady=20)

    tk.Label(card, text="WELCOME", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 4))
    tk.Label(card, text="Select an option to continue", bg=BG_CARD, fg=FG_MUTED, font=FONT_SUBTITLE).pack(pady=(0, 20))

    make_button(card, "1. Login", login, ACCENT_BLUE, ACCENT_BLUE_HOVER).pack(pady=6)
    make_button(card, "2. Sign up", signup, ACCENT_GREEN, ACCENT_GREEN_HOVER).pack(pady=6)
    make_button(card, "3. Admin Access", admin, ACCENT_PURPLE, ACCENT_PURPLE_HOVER).pack(pady=6)
    make_button(card, "0. Exit", exit_program, ACCENT_RED, ACCENT_RED_HOVER).pack(pady=(14, 0))

    root.mainloop()


def login():
    win = tk.Toplevel(root)
    win.title("User Login")
    win.configure(bg=BG_DARK)
    win.resizable(False, False)
    center_window(win, 380, 310)
    win.grab_set()

    card = tk.Frame(win, bg=BG_CARD, padx=28, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=18, pady=18)

    tk.Label(card, text="USER LOGIN", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 14))

    tk.Label(card, text="Enter Username:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    username_entry = make_entry(card)
    username_entry.pack(fill="x", pady=(4, 10), ipady=5)
    username_entry.focus_set()

    tk.Label(card, text="Enter Password:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    password_entry = make_entry(card, show="*")
    password_entry.pack(fill="x", pady=(4, 18), ipady=5)

    def submit_login():
        username = username_entry.get().strip()
        password = password_entry.get()
        query = "SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(query, (username, password))
        user = cursor.fetchone()
        if user:
            messagebox.showinfo("Login Successful", f"Login Successful! Welcome back, {username}", parent=win)
            win.destroy()
            main(user[0])
        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password\nTry Again...", parent=win)

    password_entry.bind("<Return>", lambda e: submit_login())
    make_button(card, "Login", submit_login, ACCENT_BLUE, ACCENT_BLUE_HOVER, width=22).pack()


def signup():
    win = tk.Toplevel(root)
    win.title("Create New Account")
    win.configure(bg=BG_DARK)
    win.resizable(False, False)
    center_window(win, 380, 380)
    win.grab_set()

    card = tk.Frame(win, bg=BG_CARD, padx=28, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=18, pady=18)

    tk.Label(card, text="CREATE NEW ACCOUNT", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 14))

    tk.Label(card, text="Enter new username:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    uname_entry = make_entry(card)
    uname_entry.pack(fill="x", pady=(4, 10), ipady=5)
    uname_entry.focus_set()

    tk.Label(card, text="Enter password:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    pass_entry = make_entry(card, show="*")
    pass_entry.pack(fill="x", pady=(4, 10), ipady=5)

    tk.Label(card, text="Re-enter password:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    check_entry = make_entry(card, show="*")
    check_entry.pack(fill="x", pady=(4, 18), ipady=5)

    def submit_signup():
        new_uname = uname_entry.get().strip()
        query = "SELECT * FROM users WHERE username = %s"
        cursor.execute(query, (new_uname,))
        user = cursor.fetchone()
        if user:
            messagebox.showwarning("Username Taken", "This username is already taken.\nPlease choose a different username...", parent=win)
            return

        new_pass = pass_entry.get()
        check = check_entry.get()
        if check == new_pass:
            query = "INSERT INTO users (username, password) VALUES (%s, %s)"
            cursor.execute(query, (new_uname, new_pass))
            con.commit()
            messagebox.showinfo("Success", "Account created successfully!", parent=win)
            win.destroy()
            login()
        else:
            messagebox.showerror("Password Mismatch", "The passwords don't match, Try again...", parent=win)

    check_entry.bind("<Return>", lambda e: submit_signup())
    make_button(card, "Sign Up", submit_signup, ACCENT_GREEN, ACCENT_GREEN_HOVER, width=22).pack()


def main(user_id):
    root.withdraw()
    win = tk.Toplevel(root)
    win.title("Main Menu")
    win.configure(bg=BG_DARK)
    win.resizable(False, False)
    center_window(win, 420, 480)
    win.protocol("WM_DELETE_WINDOW", exit_program)

    def logout():
        win.destroy()
        root.deiconify()

    card = tk.Frame(win, bg=BG_CARD, padx=32, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=20, pady=20)

    tk.Label(card, text="MAIN MENU", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 4))
    tk.Label(card, text=f"Logged in as User ID: {user_id}", bg=BG_CARD, fg=FG_MUTED, font=FONT_SUBTITLE).pack(pady=(0, 18))

    make_button(card, "1. View Marketplace", lambda: inv(win), ACCENT_BLUE, ACCENT_BLUE_HOVER).pack(pady=5)
    make_button(card, "2. View Cart", lambda: view_cart(user_id, win), ACCENT_BLUE, ACCENT_BLUE_HOVER).pack(pady=5)
    make_button(card, "3. Add Item to Cart", lambda: add_item(user_id, win), ACCENT_GREEN, ACCENT_GREEN_HOVER).pack(pady=5)
    make_button(card, "4. Remove Item from Cart", lambda: remove_item(user_id, win), ACCENT_PURPLE, ACCENT_PURPLE_HOVER).pack(pady=5)
    make_button(card, "5. Checkout & Invoice", lambda: checkout(user_id, win), ACCENT_GREEN, ACCENT_GREEN_HOVER).pack(pady=5)
    make_button(card, "0. Logout", logout, ACCENT_RED, ACCENT_RED_HOVER).pack(pady=(14, 0))


def inv(parent=None):
    win = tk.Toplevel(parent or root)
    win.title("Marketplace")
    win.configure(bg=BG_DARK)
    center_window(win, 640, 400)

    tk.Label(win, text="MARKETPLACE", bg=BG_DARK, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(16, 10))

    frame = tk.Frame(win, bg=BG_DARK, padx=18)
    frame.pack(expand=True, fill="both")

    columns = ("id", "name", "qty", "price")
    tree = ttk.Treeview(frame, columns=columns, show="headings", style="Dark.Treeview")
    tree.heading("id", text="ID")
    tree.heading("name", text="Product Name")
    tree.heading("qty", text="Qty")
    tree.heading("price", text="Price")

    tree.column("id", width=60, anchor="center")
    tree.column("name", width=260, anchor="w")
    tree.column("qty", width=80, anchor="center")
    tree.column("price", width=130, anchor="e")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview, style="Dark.Vertical.TScrollbar")
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side="left", expand=True, fill="both")
    scrollbar.pack(side="right", fill="y")

    tree.tag_configure("alt", background=BG_ROW_ALT)

    def load_items():
        for row_id in tree.get_children():
            tree.delete(row_id)
        cursor.execute("SELECT * FROM items")
        items = cursor.fetchall()
        for idx, row in enumerate(items):
            tag = ("alt",) if idx % 2 else ()
            tree.insert("", "end", values=(row[0], row[1], row[2], f"Rs.{row[3]}"), tags=tag)

    entry = (win, load_items)
    open_inv_refreshers.append(entry)

    def close_inv():
        if entry in open_inv_refreshers:
            open_inv_refreshers.remove(entry)
        win.destroy()

    win.protocol("WM_DELETE_WINDOW", close_inv)
    load_items()

    make_button(win, "Close", close_inv, ACCENT_RED, ACCENT_RED_HOVER, width=16).pack(pady=14)


def view_cart(user_id, parent=None):
    win = tk.Toplevel(parent or root)
    win.title("Shopping Cart")
    win.configure(bg=BG_DARK)
    center_window(win, 640, 400)

    tk.Label(win, text="SHOPPING CART", bg=BG_DARK, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(16, 10))

    frame = tk.Frame(win, bg=BG_DARK, padx=18)
    frame.pack(expand=True, fill="both")

    columns = ("cart_id", "name", "qty", "price")
    tree = ttk.Treeview(frame, columns=columns, show="headings", style="Dark.Treeview")
    tree.heading("cart_id", text="Cart ID")
    tree.heading("name", text="Product Name")
    tree.heading("qty", text="Qty")
    tree.heading("price", text="Price")

    tree.column("cart_id", width=80, anchor="center")
    tree.column("name", width=260, anchor="w")
    tree.column("qty", width=80, anchor="center")
    tree.column("price", width=130, anchor="e")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview, style="Dark.Vertical.TScrollbar")
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side="left", expand=True, fill="both")
    scrollbar.pack(side="right", fill="y")

    tree.tag_configure("alt", background=BG_ROW_ALT)

    def load_cart():
        for row_id in tree.get_children():
            tree.delete(row_id)
        query = "SELECT cart_id, name, quantity, price FROM cart WHERE user_id = %s"
        cursor.execute(query, (user_id,))
        items = cursor.fetchall()
        for idx, row in enumerate(items):
            tag = ("alt",) if idx % 2 else ()
            tree.insert("", "end", values=(row[0], row[1], row[2], f"Rs.{row[3]}"), tags=tag)

    entry = (win, load_cart)
    open_cart_refreshers.append(entry)

    def close_cart():
        if entry in open_cart_refreshers:
            open_cart_refreshers.remove(entry)
        win.destroy()

    win.protocol("WM_DELETE_WINDOW", close_cart)
    load_cart()

    make_button(win, "Close", close_cart, ACCENT_RED, ACCENT_RED_HOVER, width=16).pack(pady=14)


def add_item(user_id, parent=None):
    win = tk.Toplevel(parent or root)
    win.title("Add to Cart")
    win.configure(bg=BG_DARK)
    win.resizable(False, False)
    center_window(win, 380, 310)
    win.grab_set()

    card = tk.Frame(win, bg=BG_CARD, padx=28, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=18, pady=18)

    tk.Label(card, text="ADD TO CART", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 14))

    tk.Label(card, text="Enter Product ID of item:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    pid_entry = make_entry(card)
    pid_entry.pack(fill="x", pady=(4, 10), ipady=5)
    pid_entry.focus_set()

    tk.Label(card, text="Enter Quantity:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    qty_entry = make_entry(card)
    qty_entry.pack(fill="x", pady=(4, 18), ipady=5)

    def submit_add():
        try:
            p_id = int(pid_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid Product ID! Please enter a whole number.", parent=win)
            return

        query = "SELECT name, quantity, price FROM items WHERE product_id = %s"
        cursor.execute(query, (p_id,))
        item = cursor.fetchone()
        if not item:
            messagebox.showerror("Not Found", "Product ID not found!", parent=win)
            return

        p_name, p_stock, p_price = item
        try:
            p_qty = int(qty_entry.get())
            if p_qty <= 0:
                messagebox.showerror("Invalid Quantity", "Quantity must be greater than 0.", parent=win)
                return
            if p_stock < p_qty:
                messagebox.showwarning("Insufficient Stock", f"Insufficient stock! Only {p_stock} items left in Marketplace.", parent=win)
                return
            query = "INSERT INTO cart (user_id, product_id, name, quantity, price) VALUES (%s,%s,%s,%s,%s)"
            cursor.execute(query, (user_id, p_id, p_name, p_qty, p_price))
            query = "UPDATE items SET quantity=quantity-%s WHERE product_id=%s"
            cursor.execute(query, (p_qty, p_id))
            con.commit()
            refresh_open_tables()
            messagebox.showinfo("Success", f"Success! Added {p_qty}x '{p_name}' to your cart.", parent=win)
            win.destroy()
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid Input!", parent=win)

    qty_entry.bind("<Return>", lambda e: submit_add())
    make_button(card, "Add to Cart", submit_add, ACCENT_GREEN, ACCENT_GREEN_HOVER, width=22).pack()


def remove_item(user_id, parent=None):
    win = tk.Toplevel(parent or root)
    win.title("Remove Item")
    win.configure(bg=BG_DARK)
    win.resizable(False, False)
    center_window(win, 380, 310)
    win.grab_set()

    card = tk.Frame(win, bg=BG_CARD, padx=28, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=18, pady=18)

    tk.Label(card, text="REMOVE ITEM", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 14))

    tk.Label(card, text="Enter Cart ID of item to remove:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    cid_entry = make_entry(card)
    cid_entry.pack(fill="x", pady=(4, 10), ipady=5)
    cid_entry.focus_set()

    tk.Label(card, text="Enter Quantity to remove:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    qty_entry = make_entry(card)
    qty_entry.pack(fill="x", pady=(4, 18), ipady=5)

    def submit_remove():
        try:
            c_id = int(cid_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid Cart ID! Please enter a whole number.", parent=win)
            return

        query = "SELECT product_id, name, quantity FROM cart WHERE cart_id = %s AND user_id = %s"
        cursor.execute(query, (c_id, user_id))
        cart_item = cursor.fetchone()
        if not cart_item:
            messagebox.showerror("Not Found", "Cart ID not found in your cart.", parent=win)
            return

        p_id, p_name, cart_qty = cart_item
        try:
            r_qty = int(qty_entry.get())
            if r_qty <= 0:
                messagebox.showerror("Invalid Quantity", "Quantity must be greater than 0.", parent=win)
                return
            if r_qty > cart_qty:
                messagebox.showwarning("Invalid Quantity", f"You cannot remove more than what is in your cart ({cart_qty} items).", parent=win)
                return
            query = "UPDATE items SET quantity=quantity+%s WHERE product_id = %s"
            cursor.execute(query, (r_qty, p_id))
            if r_qty == cart_qty:
                query = "DELETE FROM cart WHERE cart_id = %s AND user_id = %s"
                cursor.execute(query, (c_id, user_id))
            else:
                query = "UPDATE cart SET quantity=quantity-%s WHERE cart_id = %s AND user_id = %s"
                cursor.execute(query, (r_qty, c_id, user_id))
            con.commit()
            refresh_open_tables()
            messagebox.showinfo("Success", f"Success! Removed {r_qty}x '{p_name}' from your cart and returned to stock.", parent=win)
            win.destroy()
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid input!", parent=win)

    qty_entry.bind("<Return>", lambda e: submit_remove())
    make_button(card, "Remove Item", submit_remove, ACCENT_RED, ACCENT_RED_HOVER, width=22).pack()


def checkout(user_id, parent=None):
    query = "SELECT name, quantity, price FROM cart WHERE user_id = %s"
    cursor.execute(query, (user_id,))
    cart_items = cursor.fetchall()
    if not cart_items:
        messagebox.showinfo("Cart Empty", "Your cart is empty!", parent=parent or root)
        return

    win = tk.Toplevel(parent or root)
    win.title("Checkout & Invoice")
    win.configure(bg=BG_DARK)
    center_window(win, 680, 520)
    win.grab_set()

    tk.Label(win, text="INVOICE", bg=BG_DARK, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(16, 10))

    frame = tk.Frame(win, bg=BG_DARK, padx=18)
    frame.pack(expand=True, fill="both")

    columns = ("name", "qty", "price", "net_price")
    tree = ttk.Treeview(frame, columns=columns, show="headings", style="Dark.Treeview")
    tree.heading("name", text="Item Name")
    tree.heading("qty", text="Qty")
    tree.heading("price", text="Price")
    tree.heading("net_price", text="Net Price")

    tree.column("name", width=260, anchor="w")
    tree.column("qty", width=80, anchor="center")
    tree.column("price", width=120, anchor="e")
    tree.column("net_price", width=130, anchor="e")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview, style="Dark.Vertical.TScrollbar")
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side="left", expand=True, fill="both")
    scrollbar.pack(side="right", fill="y")

    grand_total = 0.0
    tree.tag_configure("alt", background=BG_ROW_ALT)
    for idx, row in enumerate(cart_items):
        p_name, qty, unit_price = row
        net_price = qty * float(unit_price)
        grand_total += net_price
        tag = ("alt",) if idx % 2 else ()
        tree.insert("", "end", values=(p_name, qty, f"Rs.{unit_price:.2f}", f"Rs.{net_price:.2f}"), tags=tag)

    total_frame = tk.Frame(win, bg=BG_CARD, padx=20, pady=12, highlightbackground=BORDER_COLOR, highlightthickness=1)
    total_frame.pack(fill="x", padx=18, pady=(12, 8))
    tk.Label(total_frame, text="TOTAL AMOUNT TO BE PAID:", bg=BG_CARD, fg=FG_MUTED, font=FONT_BUTTON).pack(side="left")
    tk.Label(total_frame, text=f"Rs.{grand_total:.2f}", bg=BG_CARD, fg=ACCENT_GREEN, font=("Segoe UI", 14, "bold")).pack(side="right")

    def confirm_order():
        confirm = messagebox.askyesno("Confirm Payment", "Confirm payment and place order?", parent=win)
        if confirm:
            query = "DELETE FROM cart WHERE user_id = %s"
            cursor.execute(query, (user_id,))
            con.commit()
            refresh_open_tables()
            messagebox.showinfo("Order Placed", "Order placed successfully! Thank you for shopping with us.", parent=win)
            win.destroy()
        else:
            messagebox.showinfo("Cancelled", "Checkout cancelled. Items remain in your cart.", parent=win)

    btn_frame = tk.Frame(win, bg=BG_DARK)
    btn_frame.pack(pady=(4, 16))
    make_button(btn_frame, "Confirm & Place Order", confirm_order, ACCENT_GREEN, ACCENT_GREEN_HOVER, width=22).pack(side="left", padx=8)
    make_button(btn_frame, "Cancel", win.destroy, ACCENT_RED, ACCENT_RED_HOVER, width=14).pack(side="left", padx=8)


def admin():
    auth_win = tk.Toplevel(root)
    auth_win.title("Admin Access")
    auth_win.configure(bg=BG_DARK)
    auth_win.resizable(False, False)
    center_window(auth_win, 380, 310)
    auth_win.grab_set()

    card = tk.Frame(auth_win, bg=BG_CARD, padx=28, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=18, pady=18)

    tk.Label(card, text="ADMIN ACCESS", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 14))

    tk.Label(card, text="Enter admin username:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    user_entry = make_entry(card)
    user_entry.pack(fill="x", pady=(4, 10), ipady=5)
    user_entry.focus_set()

    tk.Label(card, text="Enter admin password:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    pass_entry = make_entry(card, show="*")
    pass_entry.pack(fill="x", pady=(4, 18), ipady=5)

    def submit_admin():
        sudo_user = user_entry.get()
        sudo_pass = pass_entry.get()
        query = "SELECT * FROM sudo WHERE sudo_username = %s AND sudo_password = %s"
        cursor.execute(query, (sudo_user, sudo_pass))
        user = cursor.fetchone()
        if user:
            messagebox.showinfo("Access Granted", "Authentication Successful!\nAccess Granted. Loading Admin Control Panel...", parent=auth_win)
            auth_win.destroy()
            open_admin_panel()
        else:
            messagebox.showerror("Authentication Failed", "Authentication Failed!", parent=auth_win)

    pass_entry.bind("<Return>", lambda e: submit_admin())
    make_button(card, "Authenticate", submit_admin, ACCENT_PURPLE, ACCENT_PURPLE_HOVER, width=22).pack()


def open_admin_panel():
    root.withdraw()
    panel = tk.Toplevel(root)
    panel.title("Admin Control Panel")
    panel.configure(bg=BG_DARK)
    panel.resizable(False, False)
    center_window(panel, 430, 440)
    panel.protocol("WM_DELETE_WINDOW", exit_program)

    def logout_admin():
        panel.destroy()
        root.deiconify()

    card = tk.Frame(panel, bg=BG_CARD, padx=32, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=20, pady=20)

    tk.Label(card, text="ADMIN CONTROL PANEL", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 4))
    tk.Label(card, text="Manage Marketplace Inventory", bg=BG_CARD, fg=FG_MUTED, font=FONT_SUBTITLE).pack(pady=(0, 18))

    make_button(card, "1. View Inventory Stock", lambda: inv(panel), ACCENT_BLUE, ACCENT_BLUE_HOVER, width=28).pack(pady=5)
    make_button(card, "2. Add New Product to Market", lambda: sudo_add_product(panel), ACCENT_GREEN, ACCENT_GREEN_HOVER, width=28).pack(pady=5)
    make_button(card, "3. Update Product Price", lambda: sudo_update_price(panel), ACCENT_PURPLE, ACCENT_PURPLE_HOVER, width=28).pack(pady=5)
    make_button(card, "4. Restock Existing Product Quantity", lambda: sudo_restock(panel), ACCENT_BLUE, ACCENT_BLUE_HOVER, width=28).pack(pady=5)
    make_button(card, "0. Log Out (Exit Admin Mode)", logout_admin, ACCENT_RED, ACCENT_RED_HOVER, width=28).pack(pady=(14, 0))


def sudo_add_product(parent=None):
    win = tk.Toplevel(parent or root)
    win.title("Add New Product")
    win.configure(bg=BG_DARK)
    win.resizable(False, False)
    center_window(win, 380, 380)
    win.grab_set()

    card = tk.Frame(win, bg=BG_CARD, padx=28, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=18, pady=18)

    tk.Label(card, text="ADD NEW PRODUCT", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 14))

    tk.Label(card, text="Enter new Product Name:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    name_entry = make_entry(card)
    name_entry.pack(fill="x", pady=(4, 10), ipady=5)
    name_entry.focus_set()

    tk.Label(card, text="Enter Initial Stock Quantity:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    qty_entry = make_entry(card)
    qty_entry.pack(fill="x", pady=(4, 10), ipady=5)

    tk.Label(card, text="Enter Product Price:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    price_entry = make_entry(card)
    price_entry.pack(fill="x", pady=(4, 18), ipady=5)

    def submit_product():
        p_name = name_entry.get()
        try:
            p_qty = int(qty_entry.get())
            p_price = float(price_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid input! Quantity must be a whole number and price must be numeric.", parent=win)
            return
        if p_qty < 0:
            messagebox.showerror("Invalid Quantity", "Quantity cannot be less than 0.", parent=win)
            return
        if p_price < 0:
            messagebox.showerror("Invalid Price", "Price cannot be less than 0.", parent=win)
            return
        query = "INSERT INTO items (name, quantity, price) VALUES (%s, %s, %s)"
        cursor.execute(query, (p_name, p_qty, p_price))
        con.commit()
        refresh_open_tables()
        messagebox.showinfo("Success", f"Success! Added {p_qty}x '{p_name}' to Marketplace.", parent=win)
        win.destroy()

    price_entry.bind("<Return>", lambda e: submit_product())
    make_button(card, "Add Product", submit_product, ACCENT_GREEN, ACCENT_GREEN_HOVER, width=22).pack()


def sudo_update_price(parent=None):
    win = tk.Toplevel(parent or root)
    win.title("Update Product Price")
    win.configure(bg=BG_DARK)
    win.resizable(False, False)
    center_window(win, 380, 310)
    win.grab_set()

    card = tk.Frame(win, bg=BG_CARD, padx=28, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=18, pady=18)

    tk.Label(card, text="UPDATE PRODUCT PRICE", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 14))

    tk.Label(card, text="Enter Product ID to update price:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    pid_entry = make_entry(card)
    pid_entry.pack(fill="x", pady=(4, 10), ipady=5)
    pid_entry.focus_set()

    tk.Label(card, text="Enter new price:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    price_entry = make_entry(card)
    price_entry.pack(fill="x", pady=(4, 18), ipady=5)

    def submit_price():
        try:
            p_id = int(pid_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid Product ID! Please enter a whole number.", parent=win)
            return
        query = "SELECT product_id, name, price FROM items WHERE product_id = %s"
        cursor.execute(query, (p_id,))
        item = cursor.fetchone()
        if not item:
            messagebox.showerror("Not Found", "Product not found.", parent=win)
            return
        p_id, p_name, p_price = item
        try:
            new_price = float(price_entry.get())
            if new_price < 0:
                messagebox.showerror("Invalid Price", "Price cannot be less than 0.", parent=win)
                return
            query = "UPDATE items SET price=%s WHERE product_id=%s"
            cursor.execute(query, (new_price, p_id))
            con.commit()
            refresh_open_tables()
            messagebox.showinfo("Success", f"Success! Price updated for '{p_name}' to Rs.{new_price}", parent=win)
            win.destroy()
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid Input!", parent=win)

    price_entry.bind("<Return>", lambda e: submit_price())
    make_button(card, "Update Price", submit_price, ACCENT_PURPLE, ACCENT_PURPLE_HOVER, width=22).pack()


def sudo_restock(parent=None):
    win = tk.Toplevel(parent or root)
    win.title("Restock Inventory")
    win.configure(bg=BG_DARK)
    win.resizable(False, False)
    center_window(win, 380, 310)
    win.grab_set()

    card = tk.Frame(win, bg=BG_CARD, padx=28, pady=24, highlightbackground=BORDER_COLOR, highlightthickness=1)
    card.pack(expand=True, fill="both", padx=18, pady=18)

    tk.Label(card, text="RESTOCK INVENTORY", bg=BG_CARD, fg=FG_TEXT, font=FONT_TITLE).pack(pady=(0, 14))

    tk.Label(card, text="Enter Product ID to restock:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    pid_entry = make_entry(card)
    pid_entry.pack(fill="x", pady=(4, 10), ipady=5)
    pid_entry.focus_set()

    tk.Label(card, text="Enter net stock quantity:", bg=BG_CARD, fg=FG_MUTED, font=FONT_LABEL, anchor="w").pack(fill="x")
    qty_entry = make_entry(card)
    qty_entry.pack(fill="x", pady=(4, 18), ipady=5)

    def submit_restock():
        try:
            p_id = int(pid_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid Product ID! Please enter a whole number.", parent=win)
            return
        query = "SELECT product_id, name, quantity FROM items WHERE product_id = %s"
        cursor.execute(query, (p_id,))
        item = cursor.fetchone()
        if not item:
            messagebox.showerror("Not Found", "Product not found.", parent=win)
            return
        p_id, p_name, p_qty = item
        try:
            new_qty = int(qty_entry.get())
            if new_qty < 0:
                messagebox.showerror("Invalid Quantity", "Quantity cannot be less than 0.", parent=win)
                return
            query = "UPDATE items SET quantity = %s WHERE product_id = %s"
            cursor.execute(query, (new_qty, p_id))
            con.commit()
            refresh_open_tables()
            messagebox.showinfo("Success", f"Success! Stock quantity for '{p_name}' has been updated to {new_qty}.", parent=win)
            win.destroy()
        except ValueError:
            messagebox.showerror("Invalid Input", "Invalid Input!", parent=win)

    qty_entry.bind("<Return>", lambda e: submit_restock())
    make_button(card, "Restock", submit_restock, ACCENT_BLUE, ACCENT_BLUE_HOVER, width=22).pack()


welcome()
