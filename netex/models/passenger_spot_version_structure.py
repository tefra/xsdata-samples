from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .locatable_spot_version_structure import LocatableSpotVersionStructure
from .table_type_enumeration import TableTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotVersionStructure(LocatableSpotVersionStructure):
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
