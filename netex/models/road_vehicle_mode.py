from __future__ import annotations

from dataclasses import dataclass, field

from .road_vehicle_mode_enumeration import RoadVehicleModeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoadVehicleMode:
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: RoadVehicleModeEnumeration = field()
