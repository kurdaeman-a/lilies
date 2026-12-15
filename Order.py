from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class Category(Enum):
    LIPS = "lips"
    EYES = "eyes"
    FACE = "face"
    SKINCARE = "skincare"
    TOOLS = "tools"


class OrderStatus(Enum):
    PENDING = "pending"
    PAID = "paid"
    SHIPPED = "shipped"
    CANCELLED = "cancelled"


@dataclass
class MakeupItem:
    name: str
    brand: str
    category: Category
    price: float
    shade: str = "N/A"
    quantity: int = 1

    @property
    def subtotal(self) -> float:
        return round(self.price * self.quantity, 2)


@dataclass
class Order:
    order_id: int
    customer: str
    items: list[MakeupItem] = field(default_factory=list)
    status: OrderStatus = OrderStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)

    def add_item(self, item: MakeupItem) -> None:
        self.items.append(item)

    def remove_item(self, name: str, shade: str | None = None) -> bool:
        for item in self.items:
            if item.name == name and (shade is None or item.shade == shade):
                self.items.remove(item)
                return True
        return False

    def items_by_category(self, category: Category) -> list[MakeupItem]:
        return [i for i in self.items if i.category == category]

    @property
    def total(self) -> float:
        return round(sum(item.subtotal for item in self.items), 2)

    def mark_paid(self) -> None:
        if self.status != OrderStatus.PENDING:
            raise ValueError(f"Cannot pay an order that is {self.status.value}")
        self.status = OrderStatus.PAID

    def cancel(self) -> None:
        if self.status == OrderStatus.SHIPPED:
            raise ValueError("Cannot cancel a shipped order")
        self.status = OrderStatus.CANCELLED

    def summary(self) -> str:
        lines = [f"💄 Order #{self.order_id} — {self.customer} ({self.status.value})"]
        for cat in Category:
            cat_items = self.items_by_category(cat)
            if not cat_items:
                continue
            lines.append(f"\n  [{cat.value.upper()}]")
            for item in cat_items:
                lines.append(
                    f"    {item.quantity}x {item.brand} {item.name} "
                    f"(shade: {item.shade}) @ {item.price:.2f} = {item.subtotal:.2f}"
                )
        lines.append(f"\n  Total: {self.total:.2f}")
        return "\n".join(lines)


if __name__ == "__main__":
    order = Order(order_id=101, customer="Sara")

    order.add_item(MakeupItem("Matte Lipstick", "GlowCo", Category.LIPS, 18.50, shade="Ruby Red"))
    order.add_item(MakeupItem("Liquid Foundation", "DewDrop", Category.FACE, 32.00, shade="Ivory 02"))
    order.add_item(MakeupItem("Mascara", "LashLab", Category.EYES, 14.75, shade="Black"))
    order.add_item(MakeupItem("Setting Spray", "DewDrop", Category.SKINCARE, 21.00, quantity=2))

    print(order.summary())
    order.mark_paid()
    print(f"\nStatus after payment: {order.status.value}")