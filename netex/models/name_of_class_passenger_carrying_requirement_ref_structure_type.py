from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPassengerCarryingRequirementRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PassengerCarryingRequirement.
    """

    PASSENGER_CARRYING_REQUIREMENT = "PassengerCarryingRequirement"
    PASSENGER_CARRYING_REQUIREMENTS_VIEW = "PassengerCarryingRequirementsView"
