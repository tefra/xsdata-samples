from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_quay_alignment_version_structure import (
    VehicleQuayAlignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleQuayAlignment(VehicleQuayAlignmentVersionStructure):
    """
    Designated Position within a VEHICLE STOPPING PLACE for a Vehicle to
    stop.

    Attributes:
        id: Identifier of VEHICLE QUAY ALIGNMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
