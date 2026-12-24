from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delivery_unit_enum_2 import DeliveryUnitEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class DeliveryUnitEnum4:
    class Meta:
        name = "_DeliveryUnitEnum"

    value: DeliveryUnitEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
