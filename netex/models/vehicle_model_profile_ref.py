from __future__ import annotations

from dataclasses import dataclass

from .vehicle_model_profile_ref_structure import (
    VehicleModelProfileRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleModelProfileRef(VehicleModelProfileRefStructure):
    """
    Reference to a VEHICLE MODEL PROFILE +V1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
