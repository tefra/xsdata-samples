from __future__ import annotations

from dataclasses import dataclass

from .mobility_service_ref_structure import MobilityServiceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommonVehicleServiceRefStructure(MobilityServiceRefStructure):
    """
    Type for a reference to an COMMON VEHICLE SERVICE.
    """
