from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.means_of_payment_enum_2 import MeansOfPaymentEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class MeansOfPaymentEnum4:
    class Meta:
        name = "_MeansOfPaymentEnum"

    value: MeansOfPaymentEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
