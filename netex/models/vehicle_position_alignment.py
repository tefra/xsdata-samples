from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_position_alignment_version_structure import (
    VehiclePositionAlignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePositionAlignment(VehiclePositionAlignmentVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
