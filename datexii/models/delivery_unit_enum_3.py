from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delivery_unit_enum_1 import DeliveryUnitEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class DeliveryUnitEnum3:
    class Meta:
        name = "_DeliveryUnitEnum"

    value: DeliveryUnitEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
