"""Camada 1 (API / Router): borda FastAPI fina chamando CouponService.

Requer instalação opcional: `pip install -e ".[web]"`.
"""

from __future__ import annotations

import sqlite3

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from repository import CouponRepository
from service import CouponNotFoundError, CouponRuleViolationError, CouponService

conn = sqlite3.connect(":memory:", check_same_thread=False)
service = CouponService(CouponRepository(conn))
app = FastAPI(title="Coupons Lean 3-Layer API", version="1.0.0")


class CreateCouponSchema(BaseModel):
    code: str = Field(min_length=3)
    discount_pct: int = Field(ge=1, le=90)
    max_uses: int = Field(gt=0)
    min_order_cents: int = Field(ge=0, default=0)


class ApplyCouponSchema(BaseModel):
    order_total_cents: int = Field(gt=0)


@app.post("/v1/coupons", status_code=201)
def create_coupon(body: CreateCouponSchema) -> dict:
    try:
        coupon = service.create_coupon(
            code=body.code,
            discount_pct=body.discount_pct,
            max_uses=body.max_uses,
            min_order_cents=body.min_order_cents,
        )
        return {"code": coupon.code, "discount_pct": coupon.discount_pct, "max_uses": coupon.max_uses}
    except CouponRuleViolationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/v1/coupons/{code}/apply")
def apply_coupon(code: str, body: ApplyCouponSchema) -> dict:
    try:
        res = service.apply_coupon(code, body.order_total_cents)
        return {
            "code": res.code,
            "discount_cents": res.discount_cents,
            "final_total_cents": res.final_total_cents,
        }
    except CouponNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except CouponRuleViolationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
