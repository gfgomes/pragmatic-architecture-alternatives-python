"""IMPERATIVE SHELL: casca fina de I/O (lê SQLite -> chama Functional Core -> salva cotação)."""

from __future__ import annotations

from datetime import date
import sqlite3
import uuid

from functional_core import PackageItem, RegionalRate, ShippingQuote, calculate_shipping_quote


def init_shipping_db(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS regional_rates (
                cep_prefix TEXT PRIMARY KEY,
                region TEXT NOT NULL,
                base_cents INTEGER NOT NULL,
                per_kg_cents INTEGER NOT NULL,
                business_days INTEGER NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS shipping_quotes (
                quote_id TEXT PRIMARY KEY,
                cep_prefix TEXT NOT NULL,
                shipping_cents INTEGER NOT NULL,
                estimated_delivery TEXT NOT NULL
            )
            """
        )


def quote_and_persist_shipping(
    conn: sqlite3.Connection,
    cep: str,
    items: tuple[PackageItem, ...],
    today: date | None = None,
) -> tuple[str, ShippingQuote]:
    """Casca imperativa fina: sem nenhum 'if' de regra de negócio!"""
    prefix = cep.replace("-", "").strip()[:2]
    row = conn.execute(
        "SELECT region, base_cents, per_kg_cents, business_days FROM regional_rates WHERE cep_prefix = ?",
        (prefix,),
    ).fetchone()
    if row is None:
        raise LookupError(f"Tarifa regional não cadastrada para prefixo CEP '{prefix}'.")

    rate = RegionalRate(region=row[0], base_cents=int(row[1]), per_kg_cents=int(row[2]), business_days=int(row[3]))

    # Delega 100% da decisão para o Functional Core puro
    quote = calculate_shipping_quote(items=items, rate=rate, quote_date=today or date.today())

    quote_id = f"qte-{uuid.uuid4().hex[:8]}"
    with conn:
        conn.execute(
            "INSERT INTO shipping_quotes (quote_id, cep_prefix, shipping_cents, estimated_delivery) VALUES (?, ?, ?, ?)",
            (quote_id, prefix, quote.shipping_cents, quote.estimated_delivery.isoformat()),
        )
    return quote_id, quote
