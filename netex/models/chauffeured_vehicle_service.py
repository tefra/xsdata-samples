from __future__ import annotations

from dataclasses import dataclass, field

from .chauffeured_vehicle_service_version_structure import (
    ChauffeuredVehicleServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ChauffeuredVehicleService(ChauffeuredVehicleServiceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
