from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_monitored_vehicle_sharing_parking_bay_ref_structure_type import (
    NameOfClassMonitoredVehicleSharingParkingBayRefStructureType,
)
from .vehicle_sharing_parking_bay_ref_structure import (
    VehicleSharingParkingBayRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MonitoredVehicleSharingParkingBayRefStructure(
    VehicleSharingParkingBayRefStructure
):
    name_of_ref_class: NameOfClassMonitoredVehicleSharingParkingBayRefStructureType = field(
        default=NameOfClassMonitoredVehicleSharingParkingBayRefStructureType.MONITORED_VEHICLE_SHARING_PARKING_BAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
