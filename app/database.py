import sqlite3
from pathlib import Path


DEFAULT_DB = Path(__file__).resolve().parent.parent / "data" / "retail.db"


def get_connection(db_path=None):
    path = Path(db_path or DEFAULT_DB)
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def init_db(db_path=None):
    connection = get_connection(db_path)
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            display_name TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price_pence INTEGER NOT NULL,
            stock INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            subtotal_pence INTEGER NOT NULL,
            discount_pence INTEGER NOT NULL,
            total_pence INTEGER NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            line_total_pence INTEGER NOT NULL,
            FOREIGN KEY(order_id) REFERENCES orders(id),
            FOREIGN KEY(product_id) REFERENCES products(id)
        );
        """
    )

    synthetic_products = [
        (1, "Campus Hoodie", 3999, 25),
        (2, "Student Notebook", 599, 100),
        (3, "Reusable Bottle", 1299, 40),
        (4, "USB-C Cable", 899, 60),
        (5, "Desk Lamp", 2499, 15),
    ]
    connection.executemany(
        "INSERT OR IGNORE INTO products (id, name, price_pence, stock) VALUES (?, ?, ?, ?)",
        synthetic_products,
    )
    connection.commit()
    connection.close()
