from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_ref_structure import VehicleRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleRef(VehicleRefStructure):
    """
    Reference to a VEHICLE.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
