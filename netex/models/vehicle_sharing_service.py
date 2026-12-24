from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_sharing_service_version_structure import (
    VehicleSharingServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingService(VehicleSharingServiceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
