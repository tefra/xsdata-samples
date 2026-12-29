from __future__ import annotations

from dataclasses import dataclass

from .vehicle_pooler_profile_ref_structure import (
    VehiclePoolerProfileRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolerProfileRef(VehiclePoolerProfileRefStructure):
    """
    Reference to a VEHICLE POOLER PROFILE usage parameter. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
