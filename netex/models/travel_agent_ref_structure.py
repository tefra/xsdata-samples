from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_travel_agent_ref_structure_type import (
    NameOfClassTravelAgentRefStructureType,
)
from .other_organisation_ref_structure import OtherOrganisationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TravelAgentRefStructure(OtherOrganisationRefStructure):
    """
    Type for a reference to a TRAVEL AGENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TravelAgentRefStructure
    """

    name_of_ref_class: NameOfClassTravelAgentRefStructureType = field(
        default=NameOfClassTravelAgentRefStructureType.TRAVEL_AGENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
