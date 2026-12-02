"""Vertical Slice 3: Relatório de Vendas por Categoria (SQL direto — zero ORM / zero Entities!)."""

from __future__ import annotations

from dataclasses import dataclass
import sqlite3


@dataclass(frozen=True)
class CategorySalesRow:
    category: str
    units_sold: int
    revenue_cents: int


def handle_sales_report_by_category(conn: sqlite3.Connection) -> list[CategorySalesRow]:
    rows = conn.execute(
        """
        SELECT p.category, SUM(s.quantity) AS units_sold, SUM(s.revenue_cents) AS revenue_cents
        FROM sales s
        JOIN products p ON p.sku = s.sku
        GROUP BY p.category
        ORDER BY revenue_cents DESC
        """
    ).fetchall()
    return [CategorySalesRow(category=r[0], units_sold=int(r[1]), revenue_cents=int(r[2])) for r in rows]
