# E-Commerce Application (CLI)

A menu-driven e-commerce application built with **Python** and **MySQL** (`mysql-connector-python`).

## Features
- **Automatic Database Setup & Cleanup**: Creates `ecom_db` with `users`, `sudo`, `items`, and `cart` tables on startup, seeds 6 preset products, and drops `ecom_db` on exit (`exit_program()`).
- **Welcome Menu**: Login, Sign Up (automatically proceeds to Login), Admin Access, and Exit.
- **User Main Menu**:
  - View Marketplace (`inv`)
  - View Cart (`view_cart`)
  - Add Item to Cart (`add_item`) with stock validation
  - Remove Item from Cart (`remove_item`) with stock restoration
  - Checkout & Invoice (`checkout`) with itemized net prices, grand total, and confirmation prompt
  - Logout
- **Admin Control Panel**:
  - Default credentials: username `sudo`, password `sudo`
  - View Inventory Stock
  - Add New Product
  - Update Product Price
  - Restock Existing Product Quantity

## Prerequisites
- Python 3.x
- MySQL Server running on `localhost` with credentials `user="root"`, `passwd="root"`
- `mysql-connector-python`

```bash
pip install mysql-connector-python
```

## How to Run
```bash
python main.py
```

## Database Schema (`ecom_db`)
- `users`: `id`, `username`, `password`
- `sudo`: `id`, `sudo_username`, `sudo_password`
- `items`: `product_id`, `name`, `quantity`, `price`
- `cart`: `cart_id`, `user_id`, `product_id`, `name`, `quantity`, `price`

> **Note:** All data is temporary—`ecom_db` is dropped when exiting the program via the Exit option.
