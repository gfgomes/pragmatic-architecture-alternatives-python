"""Padrão Transaction Script: Onboarding e KYC de Sellers em Marketplace.

Cada operação é uma função direta com transação SQL explícita (`with conn:`).
Perfeito quando o fluxo é linear e não justifica Aggregates nem 4 camadas.
"""

from __future__ import annotations

from dataclasses import dataclass
import re
import sqlite3
import uuid


@dataclass(frozen=True)
class SellerRecord:
    seller_id: str
    legal_name: str
    cnpj: str
    email: str
    status: str


def init_schema(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS sellers (
                seller_id TEXT PRIMARY KEY,
                legal_name TEXT NOT NULL,
                cnpj TEXT UNIQUE NOT NULL,
                email TEXT NOT NULL,
                status TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS seller_audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                seller_id TEXT NOT NULL,
                action TEXT NOT NULL,
                actor TEXT NOT NULL
            )
            """
        )


def _normalize_cnpj(raw: str) -> str:
    digits = re.sub(r"\D", "", raw)
    if len(digits) != 14:
        raise ValueError("CNPJ deve conter exatamente 14 dígitos numéricos.")
    return digits


def register_seller(conn: sqlite3.Connection, legal_name: str, cnpj: str, email: str) -> SellerRecord:
    """Transaction Script 1: cadastra novo seller como PENDING_KYC e grava auditoria."""
    clean_name = legal_name.strip()
    if len(clean_name) < 3:
        raise ValueError("Razão social deve ter pelo menos 3 caracteres.")
    if "@" not in email:
        raise ValueError("E-mail inválido.")
    clean_cnpj = _normalize_cnpj(cnpj)
    seller_id = f"sel-{uuid.uuid4().hex[:8]}"

    with conn:
        conn.execute(
            "INSERT INTO sellers (seller_id, legal_name, cnpj, email, status) VALUES (?, ?, ?, ?, ?)",
            (seller_id, clean_name, clean_cnpj, email.strip().lower(), "PENDING_KYC"),
        )
        conn.execute(
            "INSERT INTO seller_audit_log (seller_id, action, actor) VALUES (?, ?, ?)",
            (seller_id, "REGISTERED", "self-service"),
        )

    return SellerRecord(seller_id, clean_name, clean_cnpj, email.strip().lower(), "PENDING_KYC")


def approve_seller(conn: sqlite3.Connection, seller_id: str, reviewer: str) -> SellerRecord:
    """Transaction Script 2: aprova KYC atomicamente se estiver em PENDING_KYC."""
    with conn:
        row = conn.execute(
            "SELECT seller_id, legal_name, cnpj, email, status FROM sellers WHERE seller_id = ?",
            (seller_id,),
        ).fetchone()
        if row is None:
            raise LookupError(f"Seller {seller_id} não encontrado.")
        if row[4] != "PENDING_KYC":
            raise ValueError(f"Só é possível aprovar sellers em PENDING_KYC (atual: {row[4]}).")

        conn.execute("UPDATE sellers SET status = 'ACTIVE' WHERE seller_id = ?", (seller_id,))
        conn.execute(
            "INSERT INTO seller_audit_log (seller_id, action, actor) VALUES (?, ?, ?)",
            (seller_id, "APPROVED_KYC", reviewer),
        )
    return SellerRecord(row[0], row[1], row[2], row[3], "ACTIVE")


def suspend_seller(conn: sqlite3.Connection, seller_id: str, reason: str, actor: str) -> None:
    """Transaction Script 3: suspende seller ativo e registra motivo na auditoria."""
    if not reason.strip():
        raise ValueError("Motivo da suspensão é obrigatório.")
    with conn:
        cur = conn.execute("UPDATE sellers SET status = 'SUSPENDED' WHERE seller_id = ?", (seller_id,))
        if cur.rowcount == 0:
            raise LookupError(f"Seller {seller_id} não encontrado.")
        conn.execute(
            "INSERT INTO seller_audit_log (seller_id, action, actor) VALUES (?, ?, ?)",
            (seller_id, f"SUSPENDED:{reason.strip()}", actor),
        )
