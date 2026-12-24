from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.organic_gas_type_enum_1 import OrganicGasTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class OrganicGasTypeEnum2:
    class Meta:
        name = "_OrganicGasTypeEnum"

    value: OrganicGasTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
