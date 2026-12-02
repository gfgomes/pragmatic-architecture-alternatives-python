"""Testes do Padrão 05 — Functional Core (zero banco/mocks) + Imperative Shell (SQLite)."""

from __future__ import annotations

from datetime import date
import sqlite3
import unittest

from functional_core import PackageItem, RegionalRate, calculate_shipping_quote
from imperative_shell import init_shipping_db, quote_and_persist_shipping


class TestFunctionalCoreShipping(unittest.TestCase):
    def setUp(self) -> None:
        self.rate_sp = RegionalRate(region="SUDESTE", base_cents=1200, per_kg_cents=350, business_days=3)

    def test_volumetric_weight_wins_for_large_light_box(self) -> None:
        # Caixa grande e leve: 40x30x30 cm = 36000 / 6000 = 6 kg cúbico (> 0.5 kg real)
        box = PackageItem("SKU-TRAVESSEIRO", weight_grams=500, height_cm=40, width_cm=30, length_cm=30, price_cents=9900)
        # Sexta-feira 2026-12-04 + 3 dias úteis = Quarta-feira 2026-12-09 (pula sábado e domingo!)
        quote = calculate_shipping_quote((box,), self.rate_sp, quote_date=date(2026, 12, 4))

        self.assertEqual(quote.billable_weight_kg, 6)
        self.assertEqual(quote.shipping_cents, 1200 + 6 * 350)
        self.assertFalse(quote.free_shipping_applied)
        self.assertEqual(quote.estimated_delivery, date(2026, 12, 9))

    def test_free_shipping_applies_above_threshold_when_not_fragile(self) -> None:
        tenis = PackageItem("SKU-TENIS", weight_grams=900, height_cm=15, width_cm=22, length_cm=32, price_cents=35000)
        quote = calculate_shipping_quote((tenis,), self.rate_sp, quote_date=date(2026, 12, 1))
        self.assertTrue(quote.free_shipping_applied)
        self.assertEqual(quote.shipping_cents, 0)

    def test_fragile_item_disables_free_shipping_and_adds_surcharge(self) -> None:
        vase = PackageItem("SKU-VASO", weight_grams=1200, height_cm=20, width_cm=20, length_cm=20, price_cents=40000, fragile=True)
        quote = calculate_shipping_quote((vase,), self.rate_sp, quote_date=date(2026, 12, 1))
        self.assertFalse(quote.free_shipping_applied)
        # 2 kg * 350 + 1200 base + 1500 frágil = 3400¢
        self.assertEqual(quote.shipping_cents, 3400)


class TestImperativeShellShipping(unittest.TestCase):
    def test_shell_reads_rate_calls_core_and_persists_quote(self) -> None:
        conn = sqlite3.connect(":memory:")
        init_shipping_db(conn)
        with conn:
            conn.execute("INSERT INTO regional_rates VALUES ('01', 'SP-CAPITAL', 1000, 300, 2)")

        item = PackageItem("SKU-LIVRO", weight_grams=600, height_cm=5, width_cm=16, length_cm=23, price_cents=8900)
        quote_id, quote = quote_and_persist_shipping(conn, cep="01310-100", items=(item,), today=date(2026, 12, 1))

        self.assertEqual(quote.shipping_cents, 1300)
        saved = conn.execute("SELECT shipping_cents FROM shipping_quotes WHERE quote_id = ?", (quote_id,)).fetchone()
        self.assertEqual(saved[0], 1300)
        conn.close()


if __name__ == "__main__":
    unittest.main()
