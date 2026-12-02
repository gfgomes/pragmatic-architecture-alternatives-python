"""Camada 3 (Repository): acesso SQLite limpo para Cupons."""

from __future__ import annotations

from dataclasses import dataclass
import sqlite3


@dataclass
class Coupon:
    code: str
    discount_pct: int
    max_uses: int
    used_count: int
    min_order_cents: int
    active: bool = True


class CouponRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self._conn = conn
        with self._conn:
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS coupons (
                    code TEXT PRIMARY KEY,
                    discount_pct INTEGER NOT NULL,
                    max_uses INTEGER NOT NULL,
                    used_count INTEGER NOT NULL DEFAULT 0,
                    min_order_cents INTEGER NOT NULL DEFAULT 0,
                    active INTEGER NOT NULL DEFAULT 1
                )
                """
            )

    def create(self, coupon: Coupon) -> Coupon:
        with self._conn:
            self._conn.execute(
                """
                INSERT INTO coupons (code, discount_pct, max_uses, used_count, min_order_cents, active)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    coupon.code,
                    coupon.discount_pct,
                    coupon.max_uses,
                    coupon.used_count,
                    coupon.min_order_cents,
                    int(coupon.active),
                ),
            )
        return coupon

    def get(self, code: str) -> Coupon | None:
        row = self._conn.execute(
            "SELECT code, discount_pct, max_uses, used_count, min_order_cents, active FROM coupons WHERE code = ?",
            (code,),
        ).fetchone()
        if not row:
            return None
        return Coupon(row[0], row[1], row[2], row[3], row[4], bool(row[5]))

    def increment_usage_if_available(self, code: str) -> bool:
        with self._conn:
            cur = self._conn.execute(
                "UPDATE coupons SET used_count = used_count + 1 WHERE code = ? AND active = 1 AND used_count < max_uses",
                (code,),
            )
            return cur.rowcount == 1
