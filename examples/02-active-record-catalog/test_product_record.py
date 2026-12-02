"""Testes do Padrão 02 — Active Record (Catálogo de Produtos)."""

from __future__ import annotations

import sqlite3
import unittest

from product_record import ProductRecord


class TestProductActiveRecord(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        ProductRecord.init_table(self.conn)

    def tearDown(self) -> None:
        self.conn.close()

    def test_save_publish_and_filter_by_category(self) -> None:
        tenis = ProductRecord("SKU-TENIS-42", "Tênis Runner Pro", "calcados", 49900).save(self.conn)
        ProductRecord("SKU-MEIA-G", "Meia Esportiva", "acessorios", 2500).publish(self.conn)

        self.assertEqual(len(ProductRecord.list_published(self.conn)), 1)

        tenis.publish(self.conn)
        published_shoes = ProductRecord.list_published(self.conn, category="calcados")
        self.assertEqual([p.sku for p in published_shoes], ["SKU-TENIS-42"])

    def test_archived_product_cannot_be_republished_directly(self) -> None:
        item = ProductRecord("SKU-JAQUETA", "Jaqueta Corta-Vento", "vestuario", 29900).save(self.conn)
        item.archive(self.conn)
        reloaded = ProductRecord.find_by_sku(self.conn, "SKU-JAQUETA")
        assert reloaded is not None
        with self.assertRaises(ValueError):
            reloaded.publish(self.conn)

    def test_rejects_non_positive_price(self) -> None:
        with self.assertRaises(ValueError):
            ProductRecord("SKU-ZERO", "Produto Inválido", "outros", 0).save(self.conn)


if __name__ == "__main__":
    unittest.main()
