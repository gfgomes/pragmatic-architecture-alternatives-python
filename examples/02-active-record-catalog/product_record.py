"""Padrão Active Record: Gestão de Catálogo de Produtos de E-Commerce.

O objeto combina estado, validação simples e operações diretas na tabela `products`.
"""

from __future__ import annotations

from dataclasses import dataclass
import sqlite3


@dataclass
class ProductRecord:
    sku: str
    title: str
    category: str
    price_cents: int
    status: str = "DRAFT"

    @staticmethod
    def init_table(conn: sqlite3.Connection) -> None:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS products (
                    sku TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    category TEXT NOT NULL,
                    price_cents INTEGER NOT NULL CHECK (price_cents > 0),
                    status TEXT NOT NULL
                )
                """
            )

    def validate(self) -> None:
        if not self.sku.strip():
            raise ValueError("SKU obrigatório.")
        if len(self.title.strip()) < 3:
            raise ValueError("Título do produto deve ter ao menos 3 caracteres.")
        if self.price_cents <= 0:
            raise ValueError("Preço em centavos deve ser maior que zero.")

    def save(self, conn: sqlite3.Connection) -> ProductRecord:
        self.validate()
        with conn:
            conn.execute(
                """
                INSERT INTO products (sku, title, category, price_cents, status)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(sku) DO UPDATE SET
                    title = excluded.title,
                    category = excluded.category,
                    price_cents = excluded.price_cents,
                    status = excluded.status
                """,
                (self.sku, self.title.strip(), self.category.strip(), self.price_cents, self.status),
            )
        return self

    def publish(self, conn: sqlite3.Connection) -> ProductRecord:
        if self.status == "ARCHIVED":
            raise ValueError("Produto arquivado não pode ser publicado diretamente.")
        self.status = "PUBLISHED"
        return self.save(conn)

    def archive(self, conn: sqlite3.Connection) -> ProductRecord:
        self.status = "ARCHIVED"
        return self.save(conn)

    @classmethod
    def find_by_sku(cls, conn: sqlite3.Connection, sku: str) -> ProductRecord | None:
        row = conn.execute(
            "SELECT sku, title, category, price_cents, status FROM products WHERE sku = ?", (sku,)
        ).fetchone()
        return cls(*row) if row else None

    @classmethod
    def list_published(cls, conn: sqlite3.Connection, category: str | None = None) -> list[ProductRecord]:
        if category:
            rows = conn.execute(
                "SELECT sku, title, category, price_cents, status FROM products WHERE status = 'PUBLISHED' AND category = ? ORDER BY sku",
                (category,),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT sku, title, category, price_cents, status FROM products WHERE status = 'PUBLISHED' ORDER BY sku"
            ).fetchall()
        return [cls(*r) for r in rows]
