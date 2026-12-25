# E-Commerce Application (Tkinter GUI)

A dark-mode **Tkinter** GUI version of [`../main.py`](../main.py), keeping the exact same program structure, validation logic, and MySQL queries.

## Features
- **Modern Dark Mode UI**: Styled slate/charcoal palette with accent buttons, masked password entries, and dark `ttk.Treeview` tables.
- **Separate Windows & Popups**: Dedicated `Toplevel` windows for menus, forms, and tables, with `messagebox` popups for errors, confirmations, and success messages.
- **Tables (`ttk.Treeview`)**:
  - Marketplace (`inv`)
  - Shopping Cart (`view_cart`)
  - Checkout & Invoice (`checkout`) with grand total display and confirm/cancel actions
- **Single-Step Forms**: Streamlined forms for Sign Up, Add Item, Remove Item, Add Product, Update Price, and Restock Inventory.
- **Clean Exit Handling**: Clicking **Exit** or the window close (`X`) button on the main windows runs `exit_program()` (drops `ecom_db` and closes the MySQL connection).

## Prerequisites
- Python 3.x (with built-in `tkinter`)
- MySQL Server running on `localhost` with credentials `user="root"`, `passwd="root"`
- `mysql-connector-python`

```bash
pip install mysql-connector-python
```

## How to Run
From the project root:
```bash
python GUI-with-tkinter/main-GUI.py
```

## Default Admin Credentials
- **Username:** `sudo`
- **Password:** `sudo`

> **Note:** `ecom_db` is created fresh on startup and dropped on exit.

## Screenshots

| Welcome Screen | User Login |
| :---: | :---: |
| ![Welcome Screen](images/welcome.png) | ![User Login](images/login.png) |

| Create New Account | User Main Menu |
| :---: | :---: |
| ![Create New Account](images/signup.png) | ![User Main Menu](images/main_menu.png) |

| Marketplace Inventory | Shopping Cart |
| :---: | :---: |
| ![Marketplace Inventory](images/marketplace.png) | ![Shopping Cart](images/shopping_cart.png) |

| Checkout & Invoice | Admin Control Panel |
| :---: | :---: |
| ![Checkout & Invoice](images/checkout_invoice.png) | ![Admin Control Panel](images/admin_panel.png) |
