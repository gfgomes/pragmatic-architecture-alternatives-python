"""Vertical Slice 2: Atualizar Preço com Proteção de Margem Mínima + Histórico de Auditoria."""

from __future__ import annotations

from dataclasses import dataclass
import sqlite3

MIN_MARGIN_RATIO = 0.10  # Margem mínima obrigatória de 10% sobre o preço de venda


@dataclass(frozen=True)
class UpdatePriceRequest:
    sku: str
    new_price_cents: int
    changed_by: str


@dataclass(frozen=True)
class UpdatePriceResponse:
    sku: str
    old_price_cents: int
    new_price_cents: int


def handle_update_price(conn: sqlite3.Connection, req: UpdatePriceRequest) -> UpdatePriceResponse:
    with conn:
        row = conn.execute(
            "SELECT cost_cents, price_cents FROM products WHERE sku = ?", (req.sku,)
        ).fetchone()
        if row is None:
            raise LookupError(f"SKU {req.sku} não encontrado.")

        cost_cents, old_price_cents = int(row[0]), int(row[1])
        if req.new_price_cents <= 0:
            raise ValueError("Novo preço deve ser positivo.")

        margin_ratio = (req.new_price_cents - cost_cents) / req.new_price_cents
        if margin_ratio < MIN_MARGIN_RATIO:
            raise ValueError(
                f"Novo preço ({req.new_price_cents}¢) viola margem mínima de 10% sobre custo ({cost_cents}¢)."
            )

        conn.execute("UPDATE products SET price_cents = ? WHERE sku = ?", (req.new_price_cents, req.sku))
        conn.execute(
            "INSERT INTO price_history (sku, old_price_cents, new_price_cents, changed_by) VALUES (?, ?, ?, ?)",
            (req.sku, old_price_cents, req.new_price_cents, req.changed_by),
        )

    return UpdatePriceResponse(sku=req.sku, old_price_cents=old_price_cents, new_price_cents=req.new_price_cents)
