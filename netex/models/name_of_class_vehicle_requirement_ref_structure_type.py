from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleRequirementRefStructureType(StrEnum):
    FACILITY_REQUIREMENT = "FacilityRequirement"
    PASSENGER_CARRYING_REQUIREMENT = "PassengerCarryingRequirement"
    PASSENGER_CARRYING_REQUIREMENTS_VIEW = "PassengerCarryingRequirementsView"
    VEHICLE_MANOEUVRING_REQUIREMENT = "VehicleManoeuvringRequirement"
