"""Testes do Padrão 04 — Vertical Slice Architecture (Backoffice)."""

from __future__ import annotations

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from features.create_product import CreateProductRequest, handle_create_product
from features.sales_report import handle_sales_report_by_category
from features.update_price import UpdatePriceRequest, handle_update_price
from shared_db import create_memory_db


class TestVerticalSliceBackoffice(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = create_memory_db()

    def tearDown(self) -> None:
        self.conn.close()

    def test_create_update_price_with_margin_guard_and_sales_report(self) -> None:
        # Fatia 1: criar produtos
        p1 = handle_create_product(
            self.conn, CreateProductRequest("SKU-TENIS", "Tênis Pro", "calcados", cost_cents=20000, price_cents=40000)
        )
        handle_create_product(
            self.conn, CreateProductRequest("SKU-MEIA", "Meia Run", "acessorios", cost_cents=800, price_cents=2500)
        )
        self.assertEqual(p1.margin_pct, 50.0)

        # Fatia 2: tentar baixar preço violando margem mínima de 10% -> bloqueado
        with self.assertRaises(ValueError):
            handle_update_price(self.conn, UpdatePriceRequest("SKU-TENIS", new_price_cents=21000, changed_by="pricing"))

        # Alteração válida grava histórico
        upd = handle_update_price(
            self.conn, UpdatePriceRequest("SKU-TENIS", new_price_cents=35000, changed_by="pricing")
        )
        self.assertEqual(upd.old_price_cents, 40000)
        self.assertEqual(upd.new_price_cents, 35000)

        # Fatia 3: relatório SQL agregado direto
        with self.conn:
            self.conn.execute("INSERT INTO sales VALUES ('s1', 'SKU-TENIS', 2, 70000)")
            self.conn.execute("INSERT INTO sales VALUES ('s2', 'SKU-MEIA', 4, 10000)")

        report = handle_sales_report_by_category(self.conn)
        self.assertEqual(len(report), 2)
        self.assertEqual(report[0].category, "calcados")
        self.assertEqual(report[0].revenue_cents, 70000)
        self.assertEqual(report[1].category, "acessorios")
        self.assertEqual(report[1].units_sold, 4)


if __name__ == "__main__":
    unittest.main()
