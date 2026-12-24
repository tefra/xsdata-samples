from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.hydrogen_fuelling_process_protocol_enum_1 import (
    HydrogenFuellingProcessProtocolEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class HydrogenFuellingProcessProtocolEnum3:
    class Meta:
        name = "_HydrogenFuellingProcessProtocolEnum"

    value: HydrogenFuellingProcessProtocolEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
