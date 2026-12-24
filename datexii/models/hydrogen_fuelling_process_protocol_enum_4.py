from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.hydrogen_fuelling_process_protocol_enum_2 import (
    HydrogenFuellingProcessProtocolEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class HydrogenFuellingProcessProtocolEnum4:
    class Meta:
        name = "_HydrogenFuellingProcessProtocolEnum"

    value: HydrogenFuellingProcessProtocolEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
