from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_management_agent_ref_structure_type import (
    NameOfClassManagementAgentRefStructureType,
)
from .other_organisation_ref_structure import OtherOrganisationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ManagementAgentRefStructure(OtherOrganisationRefStructure):
    """
    Type for a reference to a MANAGEMENT AGENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ManagementAgentRefStructure
    """

    name_of_ref_class: NameOfClassManagementAgentRefStructureType = field(
        default=NameOfClassManagementAgentRefStructureType.MANAGEMENT_AGENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
