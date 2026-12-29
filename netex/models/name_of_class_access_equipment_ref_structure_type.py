from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassAccessEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    AccessEquipment.
    """

    CROSSING_EQUIPMENT = "CrossingEquipment"
    ENTRANCE_EQUIPMENT = "EntranceEquipment"
    ESCALATOR_EQUIPMENT = "EscalatorEquipment"
    LIFT_CALL_EQUIPMENT = "LiftCallEquipment"
    LIFT_EQUIPMENT = "LiftEquipment"
    PLACE_LIGHTING = "PlaceLighting"
    QUEUEING_EQUIPMENT = "QueueingEquipment"
    RAMP_EQUIPMENT = "RampEquipment"
    ROUGH_SURFACE = "RoughSurface"
    STAIRCASE_EQUIPMENT = "StaircaseEquipment"
    TRAVELATOR_EQUIPMENT = "TravelatorEquipment"
