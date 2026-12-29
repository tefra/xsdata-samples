from __future__ import annotations

from dataclasses import dataclass

from .wheelchair_vehicle_ref_structure import WheelchairVehicleRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WheelchairVehicleRef(WheelchairVehicleRefStructure):
    """
    Reference to a WHEELCHAIR VEHICLE EQUIPMENT.

    DEPRECATED -v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
