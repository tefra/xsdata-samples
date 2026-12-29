from __future__ import annotations

from dataclasses import dataclass, field

from .entrance_refs_rel_structure import EntranceRefsRelStructure
from .parking_bays_rel_structure import ParkingBaysRelStructure
from .parking_component_version_structure import (
    ParkingComponentVersionStructure,
)
from .parking_properties import ParkingProperties
from .parking_properties_rel_structure import ParkingPropertiesRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingAreaVersionStructure(ParkingComponentVersionStructure):
    """
    Type for a PARKING AREA.

    Attributes:
        total_capacity: Total number of parking places in PARKING AREA.
        number_of_bays_with_recharging: Total number of parking places
            supporting electric car recharging in PARKING AREA.
        parking_properties_or_parking_properties:
        bays: Bays within PARKING AREA.
        entrances: ENTRANCEs to PARKING AREA.
    """

    class Meta:
        name = "ParkingArea_VersionStructure"

    total_capacity: int | None = field(
        default=None,
        metadata={
            "name": "TotalCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_bays_with_recharging: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfBaysWithRecharging",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parking_properties_or_parking_properties: (
        ParkingProperties | ParkingPropertiesRelStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ParkingProperties",
                    "type": ParkingProperties,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "parkingProperties",
                    "type": ParkingPropertiesRelStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    bays: ParkingBaysRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entrances: EntranceRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
