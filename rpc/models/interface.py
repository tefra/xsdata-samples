from __future__ import annotations

from dataclasses import dataclass, field

from rpc.models.types import (
    Order,
    Status,
)

__NAMESPACE__ = "urn:orders:messages"


@dataclass(kw_only=True)
class CancelOrder:
    class Meta:
        namespace = "urn:orders:messages"

    order_id: int = field(
        metadata={
            "name": "orderId",
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class PlaceOrder:
    class Meta:
        namespace = "urn:orders:messages"

    customer: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    order: Order = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class PlaceOrderResult:
    class Meta:
        namespace = "urn:orders:messages"

    order_id: int = field(
        metadata={
            "name": "orderId",
            "type": "Element",
            "namespace": "",
        }
    )
    status: Status = field(
        metadata={
            "type": "Element",
            "namespace": "##lazy",
        }
    )
