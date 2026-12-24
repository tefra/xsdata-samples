from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_type_zone_restriction_version_structure import (
    VehicleTypeZoneRestrictionVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleTypeZoneRestriction(VehicleTypeZoneRestrictionVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
