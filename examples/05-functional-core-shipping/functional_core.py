"""FUNCTIONAL CORE: 100% funções puras e estruturas imutáveis.

ZERO imports de banco, rede, arquivos ou `datetime.now()`!
Toda entrada (inclusive `quote_date`) entra como parâmetro -> testes determinísticos em < 1ms.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
import math

FREE_SHIPPING_THRESHOLD_CENTS = 29900  # Frete grátis acima de R$ 299,00 (exceto se frágil/pesado)
FRAGILE_SURCHARGE_CENTS = 1500         # R$ 15,00 por pedido contendo item frágil
VOLUMETRIC_DIVISOR = 6000              # Fator padrão brasileiro: (cm³ / 6000) -> kg cúbico


@dataclass(frozen=True)
class PackageItem:
    sku: str
    weight_grams: int
    height_cm: int
    width_cm: int
    length_cm: int
    price_cents: int
    fragile: bool = False


@dataclass(frozen=True)
class RegionalRate:
    region: str
    base_cents: int
    per_kg_cents: int
    business_days: int


@dataclass(frozen=True)
class ShippingQuote:
    region: str
    billable_weight_kg: int
    shipping_cents: int
    free_shipping_applied: bool
    estimated_delivery: date


def _add_business_days(start: date, business_days: int) -> date:
    current = start
    remaining = business_days
    while remaining > 0:
        current += timedelta(days=1)
        if current.weekday() < 5:  # 0=seg .. 4=sex
            remaining -= 1
    return current


def calculate_billable_weight_kg(items: tuple[PackageItem, ...]) -> int:
    """Peso cobrável = teto em kg do maior valor entre peso real e peso cúbico."""
    real_kg = sum(i.weight_grams for i in items) / 1000.0
    volumetric_kg = sum((i.height_cm * i.width_cm * i.length_cm) / VOLUMETRIC_DIVISOR for i in items)
    return max(1, math.ceil(max(real_kg, volumetric_kg)))


def calculate_shipping_quote(
    items: tuple[PackageItem, ...],
    rate: RegionalRate,
    quote_date: date,
) -> ShippingQuote:
    """Função pura de cotação de frete e prazo útil."""
    if not items:
        raise ValueError("Cotação de frete exige ao menos 1 item.")

    billable_kg = calculate_billable_weight_kg(items)
    cart_total_cents = sum(i.price_cents for i in items)
    has_fragile = any(i.fragile for i in items)

    estimated_delivery = _add_business_days(quote_date, rate.business_days)

    # Regra de negócio: frete grátis acima de R$ 299 apenas para encomendas <= 10kg e sem itens frágeis
    if cart_total_cents >= FREE_SHIPPING_THRESHOLD_CENTS and billable_kg <= 10 and not has_fragile:
        return ShippingQuote(
            region=rate.region,
            billable_weight_kg=billable_kg,
            shipping_cents=0,
            free_shipping_applied=True,
            estimated_delivery=estimated_delivery,
        )

    shipping_cents = rate.base_cents + (billable_kg * rate.per_kg_cents)
    if has_fragile:
        shipping_cents += FRAGILE_SURCHARGE_CENTS

    return ShippingQuote(
        region=rate.region,
        billable_weight_kg=billable_kg,
        shipping_cents=shipping_cents,
        free_shipping_applied=False,
        estimated_delivery=estimated_delivery,
    )
