from __future__ import annotations

from dataclasses import dataclass

from .addressable_place_version_structure import (
    AddressablePlaceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPlaceDummy(AddressablePlaceVersionStructure):
    """
    DUMMY type to workaround SG limitation.
    """

    class Meta:
        name = "VehicleMeetingPlace_Dummy"
        namespace = "http://www.netex.org.uk/netex"
