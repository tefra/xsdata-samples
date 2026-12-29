from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSpotEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SpotEquipment.
    """

    BED_EQUIPMENT = "BedEquipment"
    LUGGAGE_SPOT_EQUIPMENT = "LuggageSpotEquipment"
    SEAT_EQUIPMENT = "SeatEquipment"
    SPOT_EQUIPMENT = "SpotEquipment"
