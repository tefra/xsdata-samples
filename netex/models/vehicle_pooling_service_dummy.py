from __future__ import annotations

from dataclasses import dataclass

from .mobility_service_version_structure import MobilityServiceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingServiceDummy(MobilityServiceVersionStructure):
    """
    Dummy type to work around SG limitation.
    """

    class Meta:
        name = "VehiclePoolingService_Dummy"
        namespace = "http://www.netex.org.uk/netex"
