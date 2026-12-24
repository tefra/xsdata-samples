from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.charging_mode_enum_2 import ChargingModeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ChargingModeEnum4:
    class Meta:
        name = "_ChargingModeEnum"

    value: ChargingModeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
