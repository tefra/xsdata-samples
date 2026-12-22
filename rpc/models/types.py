from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

__NAMESPACE__ = "urn:orders:types"


@dataclass(kw_only=True)
class Order:
    sku: str = field(
        metadata={
            "type": "Element",
            "namespace": "urn:orders:types",
        }
    )
    quantity: int = field(
        metadata={
            "type": "Element",
            "namespace": "urn:orders:types",
        }
    )


@dataclass(kw_only=True)
class OrderRejected:
    class Meta:
        namespace = "urn:orders:types"

    reason: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class Session:
    class Meta:
        namespace = "urn:orders:types"

    token: str = field(
        metadata={
            "type": "Element",
        }
    )


class Status(StrEnum):
    ACCEPTED = "accepted"
    PENDING = "pending"
