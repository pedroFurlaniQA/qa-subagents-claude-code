"""Simple shopping cart - the system under test (SUT) for this POC.

The full business rules live in stories/US-001-coupons.md.
"""
from dataclasses import dataclass, field

SHIPPING_FEE = 20.00
MAX_QTY_PER_ITEM = 10


class CartError(ValueError):
    """Cart business-rule error."""


@dataclass
class Item:
    sku: str
    price: float
    qty: int


@dataclass
class Cart:
    items: list[Item] = field(default_factory=list)
    coupons: list[str] = field(default_factory=list)

    def add_item(self, sku: str, price: float, qty: int = 1) -> None:
        if price <= 0:
            raise CartError("price must be greater than zero")
        if qty > MAX_QTY_PER_ITEM:
            raise CartError(f"qty must be at most {MAX_QTY_PER_ITEM}")
        self.items.append(Item(sku, price, qty))

    def apply_coupon(self, code: str) -> None:
        code = code.strip().upper()
        if code not in ("SAVE10", "FREESHIP"):
            raise CartError("invalid coupon")
        self.coupons.append(code)

    def subtotal(self) -> float:
        return round(sum(i.price * i.qty for i in self.items), 2)

    def discount(self) -> float:
        if "SAVE10" in self.coupons and self.subtotal() > 100:
            return round(self.subtotal() * 0.10, 2)
        return 0.0

    def shipping(self) -> float:
        if not self.items:
            return 0.0
        if "FREESHIP" in self.coupons and self.subtotal() >= 200:
            return 0.0
        return SHIPPING_FEE

    def total(self) -> float:
        return round(max(self.subtotal() - self.discount() + self.shipping(), 0), 2)
