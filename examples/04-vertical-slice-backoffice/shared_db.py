"""Infraestrutura mínima compartilhada pelas Vertical Slices (apenas schema SQLite)."""

from __future__ import annotations

import sqlite3


def create_memory_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    with conn:
        conn.execute(
            """
            CREATE TABLE products (
                sku TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                cost_cents INTEGER NOT NULL,
                price_cents INTEGER NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE price_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sku TEXT NOT NULL,
                old_price_cents INTEGER NOT NULL,
                new_price_cents INTEGER NOT NULL,
                changed_by TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE sales (
                sale_id TEXT PRIMARY KEY,
                sku TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                revenue_cents INTEGER NOT NULL
            )
            """
        )
    return conn
