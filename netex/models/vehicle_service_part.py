from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_service_part_version_structure import (
    VehicleServicePartVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleServicePart(VehicleServicePartVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
