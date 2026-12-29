from __future__ import annotations

from dataclasses import dataclass, field

from .parking_bay_condition_version_structure import (
    ParkingBayConditionVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingBayCondition(ParkingBayConditionVersionStructure):
    """
    A record of the status of the PARKING BAY at a given moment in time.
    +v1.2.2.

    Attributes:
        id: Identifier of PARKING BAY STATUS.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
