"""Testes do Padrão 03 — 3 Camadas Enxutas (Gestão de Cupons)."""

from __future__ import annotations

import sqlite3
import unittest

from repository import CouponRepository
from service import CouponNotFoundError, CouponRuleViolationError, CouponService


class TestLeanLayeredCoupons(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        self.service = CouponService(CouponRepository(self.conn))

    def tearDown(self) -> None:
        self.conn.close()

    def test_create_and_apply_coupon_respecting_min_order_and_max_uses(self) -> None:
        self.service.create_coupon("PROMO15", discount_pct=15, max_uses=1, min_order_cents=10000)

        # Pedido abaixo do mínimo -> bloqueado
        with self.assertRaises(CouponRuleViolationError):
            self.service.apply_coupon("promo15", order_total_cents=5000)

        # Pedido válido -> 15% de R$ 200,00 = R$ 30,00
        res = self.service.apply_coupon("promo15", order_total_cents=20000)
        self.assertEqual(res.discount_cents, 3000)
        self.assertEqual(res.final_total_cents, 17000)

        # Segundo uso excede max_uses=1 -> bloqueado atomicamente
        with self.assertRaises(CouponRuleViolationError):
            self.service.apply_coupon("PROMO15", order_total_cents=20000)

    def test_unknown_coupon_raises_not_found(self) -> None:
        with self.assertRaises(CouponNotFoundError):
            self.service.apply_coupon("NAOEXISTE", order_total_cents=10000)


if __name__ == "__main__":
    unittest.main()
