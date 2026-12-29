from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPassengerEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PassengerEquipment.
    """

    ACCESS_VEHICLE_EQUIPMENT = "AccessVehicleEquipment"
    ACTUAL_VEHICLE_EQUIPMENT = "ActualVehicleEquipment"
    HELP_POINT_EQUIPMENT = "HelpPointEquipment"
    PASSENGER_BEACON_EQUIPMENT = "PassengerBeaconEquipment"
    PASSENGER_INFORMATION_EQUIPMENT = "PassengerInformationEquipment"
    PASSENGER_SAFETY_EQUIPMENT = "PassengerSafetyEquipment"
    RUBBISH_DISPOSAL_EQUIPMENT = "RubbishDisposalEquipment"
    SANITARY_EQUIPMENT = "SanitaryEquipment"
    TICKET_VALIDATOR_EQUIPMENT = "TicketValidatorEquipment"
    TICKETING_EQUIPMENT = "TicketingEquipment"
    WHEELCHAIR_VEHICLE_EQUIPMENT = "WheelchairVehicleEquipment"
