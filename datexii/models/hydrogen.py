from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.hydrogen_refuelling_mode_enum_2 import (
    HydrogenRefuellingModeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class Hydrogen:
    refuelling_mode: list[HydrogenRefuellingModeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "refuellingMode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
            "min_occurs": 1,
        },
    )
    cumulative_capacityper_day: float = field(
        metadata={
            "name": "cumulativeCapacityperDay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    hydrogen_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_hydrogenExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
