from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.means_of_payment_enum_1 import MeansOfPaymentEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class MeansOfPaymentEnum3:
    class Meta:
        name = "_MeansOfPaymentEnum"

    value: MeansOfPaymentEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
