from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_pooling_service_version_structure import (
    VehiclePoolingServiceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingService(VehiclePoolingServiceVersionStructure):
    """
    A transport service that connects users (driver and passenger(s)) for
    carrying out trips. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
