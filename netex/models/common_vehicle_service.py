from __future__ import annotations

from dataclasses import dataclass, field

from .common_vehicle_service_version_structure import (
    CommonVehicleServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommonVehicleService(CommonVehicleServiceVersionStructure):
    """
    A transport service offer related to VEHICLEs. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
