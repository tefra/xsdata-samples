from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .locker_type_enumeration import LockerTypeEnumeration
from .locking_type_enumeration import LockingTypeEnumeration
from .site_equipment_version_structure import SiteEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageLockerEquipmentVersionStructure(SiteEquipmentVersionStructure):
    """
    Type for a Luggage Locker.

    Attributes:
        number_of_lockers: Number of LOCKERs.
        locker_width: Width of Locker.
        locker_height: Height of Locker.
        locker_depth: Depth of Locker.
        locker_type: Type of Locker.
        locking_type: Type of lock. +v1.1
        wheelchair_accepted: Whether a wheelchair may be stored in the
            locker. +v1.1
        blind_accessible: Whether a visually impaired person may use the
            mechanism. +v1.
    """

    class Meta:
        name = "LuggageLockerEquipment_VersionStructure"

    number_of_lockers: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfLockers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locker_width: Decimal | None = field(
        default=None,
        metadata={
            "name": "LockerWidth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locker_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "LockerHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locker_depth: Decimal | None = field(
        default=None,
        metadata={
            "name": "LockerDepth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locker_type: LockerTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "LockerType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locking_type: LockingTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "LockingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_accepted: bool | None = field(
        default=None,
        metadata={
            "name": "WheelchairAccepted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    blind_accessible: bool | None = field(
        default=None,
        metadata={
            "name": "BlindAccessible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
