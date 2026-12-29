from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPlaceEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PlaceEquipment.
    """

    BATTERY_EQUIPMENT = "BatteryEquipment"
    CROSSING_EQUIPMENT = "CrossingEquipment"
    CYCLE_STORAGE_EQUIPMENT = "CycleStorageEquipment"
    ENTRANCE_EQUIPMENT = "EntranceEquipment"
    ESCALATOR_EQUIPMENT = "EscalatorEquipment"
    GENERAL_SIGN = "GeneralSign"
    HEADING_SIGN = "HeadingSign"
    LIFT_CALL_EQUIPMENT = "LiftCallEquipment"
    LIFT_EQUIPMENT = "LiftEquipment"
    LUGGAGE_LOCKER_EQUIPMENT = "LuggageLockerEquipment"
    OTHER_PLACE_EQUIPMENT = "OtherPlaceEquipment"
    PLACE_LIGHTING = "PlaceLighting"
    PLACE_SIGN = "PlaceSign"
    QUEUEING_EQUIPMENT = "QueueingEquipment"
    RAMP_EQUIPMENT = "RampEquipment"
    REFUELLING_EQUIPMENT = "RefuellingEquipment"
    ROUGH_SURFACE = "RoughSurface"
    SEATING_EQUIPMENT = "SeatingEquipment"
    SHELTER_EQUIPMENT = "ShelterEquipment"
    SIGN_EQUIPMENT = "SignEquipment"
    STAIRCASE_EQUIPMENT = "StaircaseEquipment"
    TRAVELATOR_EQUIPMENT = "TravelatorEquipment"
    TROLLEY_STAND_EQUIPMENT = "TrolleyStandEquipment"
    VEHICLE_CHARGING_EQUIPMENT = "VehicleChargingEquipment"
    WAITING_ROOM_EQUIPMENT = "WaitingRoomEquipment"
