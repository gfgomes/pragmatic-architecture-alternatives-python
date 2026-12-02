"""Vertical Slice 1: Cadastrar Produto no Backoffice (Input + Validação + SQL + Output juntos)."""

from __future__ import annotations

from dataclasses import dataclass
import sqlite3


@dataclass(frozen=True)
class CreateProductRequest:
    sku: str
    title: str
    category: str
    cost_cents: int
    price_cents: int


@dataclass(frozen=True)
class CreateProductResponse:
    sku: str
    margin_pct: float


def handle_create_product(conn: sqlite3.Connection, req: CreateProductRequest) -> CreateProductResponse:
    if not req.sku.strip() or len(req.title.strip()) < 3:
        raise ValueError("SKU e título (mín. 3 chars) são obrigatórios.")
    if req.cost_cents <= 0 or req.price_cents <= req.cost_cents:
        raise ValueError("Preço de venda deve ser estritamente maior que o custo.")

    with conn:
        conn.execute(
            "INSERT INTO products (sku, title, category, cost_cents, price_cents) VALUES (?, ?, ?, ?, ?)",
            (req.sku.strip(), req.title.strip(), req.category.strip(), req.cost_cents, req.price_cents),
        )

    margin_pct = round(((req.price_cents - req.cost_cents) / req.price_cents) * 100, 2)
    return CreateProductResponse(sku=req.sku.strip(), margin_pct=margin_pct)
