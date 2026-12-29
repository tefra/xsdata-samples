from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .locatable_spot_version_structure import LocatableSpotVersionStructure
from .table_type_enumeration import TableTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotVersionStructure(LocatableSpotVersionStructure):
    """
    Type for a PASSENGER SPOT.

    Attributes:
        table_type: Whether PASSENGER SPOT faces table.
        has_armrest: Whether PASSENGER SPOT has an armrest
        leg_space: Leg space available.
        has_power: Whether PASSENGER SPOT has a power socket.
        is_by_window: Whether PASSENGER SPOT is near a window.
        is_by_aisle: Whether PASSENGER SPOT is next to an aisle.
        is_between_seats: Whether PASSENGER SPOT is between two seats,
            i.e. not next to aisle or a window with seat on either side.
        is_in_front_row: Whether PASSENGER SPOT is in the front row.
        is_in_end_row: Whether PASSENGER SPOT is in the end row, next to
            a wall.
        is_facing_window: Whether PASSENGER SPOT is facing a window.
        is_facing_aisle: Whether PASSENGER SPOT is facing an aisle.
    """

    class Meta:
        name = "PassengerSpot_VersionStructure"

    table_type: TableTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "TableType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_armrest: bool | None = field(
        default=None,
        metadata={
            "name": "HasArmrest",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    leg_space: Decimal | None = field(
        default=None,
        metadata={
            "name": "LegSpace",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_power: bool | None = field(
        default=None,
        metadata={
            "name": "HasPower",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_by_window: bool | None = field(
        default=None,
        metadata={
            "name": "IsByWindow",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_by_aisle: bool | None = field(
        default=None,
        metadata={
            "name": "IsByAisle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_between_seats: bool | None = field(
        default=None,
        metadata={
            "name": "IsBetweenSeats",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_in_front_row: bool | None = field(
        default=None,
        metadata={
            "name": "IsInFrontRow",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_in_end_row: bool | None = field(
        default=None,
        metadata={
            "name": "IsInEndRow",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_facing_window: bool | None = field(
        default=None,
        metadata={
            "name": "IsFacingWindow",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_facing_aisle: bool | None = field(
        default=None,
        metadata={
            "name": "IsFacingAisle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
