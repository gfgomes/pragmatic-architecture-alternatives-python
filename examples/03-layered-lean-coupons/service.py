"""Camada 2 (Service): regras de negócio leves de Cupons sem saber nada de HTTP."""

from __future__ import annotations

from dataclasses import dataclass

from repository import Coupon, CouponRepository


class CouponError(Exception):
    """Erro base de cupom."""


class CouponNotFoundError(CouponError):
    pass


class CouponRuleViolationError(CouponError):
    pass


@dataclass(frozen=True)
class ApplyCouponResult:
    code: str
    discount_cents: int
    final_total_cents: int


class CouponService:
    def __init__(self, repo: CouponRepository) -> None:
        self._repo = repo

    def create_coupon(
        self, code: str, discount_pct: int, max_uses: int, min_order_cents: int = 0
    ) -> Coupon:
        clean_code = code.strip().upper()
        if len(clean_code) < 3:
            raise CouponRuleViolationError("Código do cupom deve ter ao menos 3 caracteres.")
        if not (1 <= discount_pct <= 90):
            raise CouponRuleViolationError("Desconto deve ficar entre 1% e 90%.")
        if max_uses <= 0:
            raise CouponRuleViolationError("max_uses deve ser positivo.")
        if min_order_cents < 0:
            raise CouponRuleViolationError("Pedido mínimo não pode ser negativo.")

        return self._repo.create(
            Coupon(
                code=clean_code,
                discount_pct=discount_pct,
                max_uses=max_uses,
                used_count=0,
                min_order_cents=min_order_cents,
                active=True,
            )
        )

    def apply_coupon(self, code: str, order_total_cents: int) -> ApplyCouponResult:
        clean_code = code.strip().upper()
        coupon = self._repo.get(clean_code)
        if coupon is None or not coupon.active:
            raise CouponNotFoundError(f"Cupom '{clean_code}' não encontrado ou inativo.")
        if order_total_cents < coupon.min_order_cents:
            raise CouponRuleViolationError(
                f"Pedido mínimo para '{clean_code}' é {coupon.min_order_cents}¢."
            )
        if not self._repo.increment_usage_if_available(clean_code):
            raise CouponRuleViolationError(f"Cupom '{clean_code}' atingiu o limite de {coupon.max_uses} usos.")

        discount_cents = (order_total_cents * coupon.discount_pct) // 100
        return ApplyCouponResult(
            code=clean_code,
            discount_cents=discount_cents,
            final_total_cents=order_total_cents - discount_cents,
        )
