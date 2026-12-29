from __future__ import annotations

from dataclasses import dataclass, field

from .limitation_status_enumeration import LimitationStatusEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LevelAccessIntoVehicle:
    """
    Whether the platform is high enough and gap is small enough for level
    access into vehicle.

    At least at a designated wheelchair door position the gap between
    platform and vehicle floor (of level access vehicle) does not exceed 75
    mm measured horizontally and 50 mm measured vertically including
    sliding step (according to PRM TSI).
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    value: LimitationStatusEnumeration = field(
        default=LimitationStatusEnumeration.UNKNOWN
    )
