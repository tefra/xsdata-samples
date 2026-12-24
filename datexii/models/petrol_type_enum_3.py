from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.petrol_type_enum_1 import PetrolTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class PetrolTypeEnum3:
    class Meta:
        name = "_PetrolTypeEnum"

    value: PetrolTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
