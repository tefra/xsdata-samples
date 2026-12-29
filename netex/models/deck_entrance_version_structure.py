from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .deck_component_version_structure import DeckComponentVersionStructure
from .deck_entrance_type_enumeration import DeckEntranceTypeEnumeration
from .sensors_in_entrance_rel_structure import SensorsInEntranceRelStructure
from .type_of_deck_entrance_usage_ref import TypeOfDeckEntranceUsageRef
from .vehicle_side_enumeration import VehicleSideEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceVersionStructure(DeckComponentVersionStructure):
    """
    Type for a DECK ENTRANCE.

    Attributes:
        vehicle_side: Side of ENTRANCE relative to forward orientation
            of VEHICLE.
        distance_from_front: Distance of forward edge of door from front
            of Vehicle..
        sequence_from_front: Positional sequence of door from front (or
            left side end) of VEHICLE. 1 - forward,
        height_from_ground: Height of ENTRANCE from ground.
        deck_entrance_type: Type of DECK ENTRANCE.
        type_of_deck_entrance_usage_ref:
        is_emergency_exit: Whether the door is an emergency Exit.
        has_door: Whether the door is automatic.
        is_automatic: Whether the door is automatic.
        sensors_in_entrance: ENTRANCE SENSORS in the DECK ENTRANCE.
    """

    class Meta:
        name = "DeckEntrance_VersionStructure"

    vehicle_side: VehicleSideEnumeration | None = field(
        default=None,
        metadata={
            "name": "VehicleSide",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    distance_from_front: Decimal | None = field(
        default=None,
        metadata={
            "name": "DistanceFromFront",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sequence_from_front: int | None = field(
        default=None,
        metadata={
            "name": "SequenceFromFront",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height_from_ground: Decimal | None = field(
        default=None,
        metadata={
            "name": "HeightFromGround",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_entrance_type: DeckEntranceTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "DeckEntranceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_deck_entrance_usage_ref: TypeOfDeckEntranceUsageRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfDeckEntranceUsageRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_emergency_exit: bool | None = field(
        default=None,
        metadata={
            "name": "IsEmergencyExit",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_door: bool | None = field(
        default=None,
        metadata={
            "name": "HasDoor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_automatic: bool | None = field(
        default=None,
        metadata={
            "name": "IsAutomatic",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sensors_in_entrance: SensorsInEntranceRelStructure | None = field(
        default=None,
        metadata={
            "name": "sensorsInEntrance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
