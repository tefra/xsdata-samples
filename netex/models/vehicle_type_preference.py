from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_type_preference_versioned_child_structure import (
    VehicleTypePreferenceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleTypePreference(VehicleTypePreferenceVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
