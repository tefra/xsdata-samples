from __future__ import annotations

from dataclasses import dataclass, field

from .multilingual_string import MultilingualString
from .vehicle_model_profile_version_structure import (
    VehicleModelProfileVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CycleModelProfileVersionStructure(VehicleModelProfileVersionStructure):
    """
    Type for a CYCLE MODEL PROFILE.

    Attributes:
        gear_type_descriotion: Description of gearing.
        battery: Whether there is a Battery
        lamps: Whether there are lights.
        helmet: Whether there is a helmet.
        pump: Whether there is a pump.
        locker: Whether there is a lockable luggage container.
        basket: Whether there is a basket.
        lock: Whether there is a lock,
    """

    class Meta:
        name = "CycleModelProfile_VersionStructure"

    gear_type_descriotion: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "GearTypeDescriotion",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    battery: bool | None = field(
        default=None,
        metadata={
            "name": "Battery",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    lamps: bool | None = field(
        default=None,
        metadata={
            "name": "Lamps",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    helmet: bool | None = field(
        default=None,
        metadata={
            "name": "Helmet",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    pump: bool | None = field(
        default=None,
        metadata={
            "name": "Pump",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locker: bool | None = field(
        default=None,
        metadata={
            "name": "Locker",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    basket: bool | None = field(
        default=None,
        metadata={
            "name": "Basket",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    lock: bool | None = field(
        default=None,
        metadata={
            "name": "Lock",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
