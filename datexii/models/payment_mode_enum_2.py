from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.payment_mode_enum_1 import PaymentModeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class PaymentModeEnum2:
    class Meta:
        name = "_PaymentModeEnum"

    value: PaymentModeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
