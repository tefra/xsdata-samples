from __future__ import annotations

from dataclasses import dataclass

from .vehicle_position_alignment_ref_structure import (
    VehiclePositionAlignmentRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePositionAlignmentRef(VehiclePositionAlignmentRefStructure):
    """
    Reference to a VEHICLE POSITION ALIGNMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
