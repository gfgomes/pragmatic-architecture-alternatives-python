"""Testes do Padrão 01 — Transaction Script (Onboarding de Seller)."""

from __future__ import annotations

import sqlite3
import unittest

from seller_onboarding import approve_seller, init_schema, register_seller, suspend_seller


class TestSellerOnboardingTransactionScript(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        init_schema(self.conn)

    def tearDown(self) -> None:
        self.conn.close()

    def test_register_approve_and_audit_trail(self) -> None:
        seller = register_seller(self.conn, "Calçados Brasil Ltda", "12.345.678/0001-99", "ops@calcados.com.br")
        self.assertEqual(seller.status, "PENDING_KYC")
        self.assertEqual(seller.cnpj, "12345678000199")

        approved = approve_seller(self.conn, seller.seller_id, reviewer="analista-kyc")
        self.assertEqual(approved.status, "ACTIVE")

        actions = [
            row[0]
            for row in self.conn.execute(
                "SELECT action FROM seller_audit_log WHERE seller_id = ? ORDER BY id", (seller.seller_id,)
            )
        ]
        self.assertEqual(actions, ["REGISTERED", "APPROVED_KYC"])

    def test_rejects_invalid_cnpj_and_duplicate_approval(self) -> None:
        with self.assertRaises(ValueError):
            register_seller(self.conn, "Loja X", "123", "a@b.com")

        seller = register_seller(self.conn, "Loja Real Ltda", "98765432000111", "loja@real.com")
        approve_seller(self.conn, seller.seller_id, reviewer="kyc-1")
        with self.assertRaises(ValueError):
            approve_seller(self.conn, seller.seller_id, reviewer="kyc-2")

    def test_suspend_requires_reason(self) -> None:
        seller = register_seller(self.conn, "Loja Beta", "11222333000144", "beta@loja.com")
        with self.assertRaises(ValueError):
            suspend_seller(self.conn, seller.seller_id, reason="   ", actor="risk")
        suspend_seller(self.conn, seller.seller_id, reason="chargeback-acima-do-limite", actor="risk")
        status = self.conn.execute("SELECT status FROM sellers WHERE seller_id = ?", (seller.seller_id,)).fetchone()[0]
        self.assertEqual(status, "SUSPENDED")


if __name__ == "__main__":
    unittest.main()
