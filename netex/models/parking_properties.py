from __future__ import annotations

from dataclasses import dataclass, field

from .parking_properties_versioned_child_structure import (
    ParkingPropertiesVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingProperties(ParkingPropertiesVersionedChildStructure):
    """
    Properties of a PARKING.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
