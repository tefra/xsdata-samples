from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.payment_timing_enum_1 import PaymentTimingEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class PaymentTimingEnum2:
    class Meta:
        name = "_PaymentTimingEnum"

    value: PaymentTimingEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
