from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .all_road_vehicle_category_enumeration import (
    AllRoadVehicleCategoryEnumeration,
)
from .locatable_spot_version_structure import LocatableSpotVersionStructure
from .transport_type_refs_rel_structure import TransportTypeRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleSpotVersionStructure(LocatableSpotVersionStructure):
    """
    Type for a PASSENGER VEHICLE SPOT.

    Attributes:
        vehicle_categories: Vehicle categories that may use PASSENGER
            VEHICLE SPOT.
        transport_types: Types of Transport that may use PASSENGER
            VEHICLE SPOT.
    """

    class Meta:
        name = "PassengerVehicleSpot_VersionStructure"

    vehicle_categories: Sequence[AllRoadVehicleCategoryEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleCategories",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    transport_types: TransportTypeRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "transportTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
