from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.charging_mode_enum_1 import ChargingModeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ChargingModeEnum3:
    class Meta:
        name = "_ChargingModeEnum"

    value: ChargingModeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
