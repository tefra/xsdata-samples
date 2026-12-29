from __future__ import annotations

from dataclasses import dataclass, field

from .stair_equipment_version_structure import StairEquipmentVersionStructure
from .stair_flights_rel_structure import StairFlightsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StaircaseEquipmentVersionStructure(StairEquipmentVersionStructure):
    """
    Type for a STAIRCASE EQUIPMENT.

    Attributes:
        continuous_handrail: Whether Handrail is continuous across
            staircase.
        without_riser: Whether openwork stairs (no riser). +v1.1
        spiral_stair: Whether Stairs are spiral.
        number_of_flights: Number of flights of Stairs.
        flights: Flight of stairs.
    """

    class Meta:
        name = "StaircaseEquipment_VersionStructure"

    continuous_handrail: bool | None = field(
        default=None,
        metadata={
            "name": "ContinuousHandrail",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    without_riser: bool | None = field(
        default=None,
        metadata={
            "name": "WithoutRiser",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    spiral_stair: bool | None = field(
        default=None,
        metadata={
            "name": "SpiralStair",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_flights: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfFlights",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flights: StairFlightsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
