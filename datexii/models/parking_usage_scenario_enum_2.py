from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.parking_usage_scenario_enum_1 import (
    ParkingUsageScenarioEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingUsageScenarioEnum2:
    class Meta:
        name = "_ParkingUsageScenarioEnum"

    value: ParkingUsageScenarioEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
