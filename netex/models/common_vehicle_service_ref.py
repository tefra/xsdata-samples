from __future__ import annotations

from dataclasses import dataclass

from .common_vehicle_service_ref_structure import (
    CommonVehicleServiceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommonVehicleServiceRef(CommonVehicleServiceRefStructure):
    """
    Identifier of an COMMON VEHICLE SERVICE. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
