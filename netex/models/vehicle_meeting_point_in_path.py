from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_meeting_point_in_path_version_structure import (
    VehicleMeetingPointInPathVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPointInPath(VehicleMeetingPointInPathVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
