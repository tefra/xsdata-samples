from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_position_alignment_version_structure import (
    VehiclePositionAlignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePositionAlignment(VehiclePositionAlignmentVersionStructure):
    """
    Designated Position within a VEHICLE STOPPING PLACE for a Vehicle to
    stop.

    Attributes:
        id: Identifier of VEHICLE POSITION ALIGNMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
