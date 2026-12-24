from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .all_road_vehicle_category_enumeration import (
    AllRoadVehicleCategoryEnumeration,
)
from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleCapacityStructure(DataManagedObjectStructure):
    vehicle_categories: Sequence[AllRoadVehicleCategoryEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleCategories",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "allPassengerVehicles",
            "tokens": True,
        },
    )
    vehicle_capacity: int | None = field(
        default=None,
        metadata={
            "name": "VehicleCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
