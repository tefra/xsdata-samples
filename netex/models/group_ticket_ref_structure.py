from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_group_ticket_ref_structure_type import (
    NameOfClassGroupTicketRefStructureType,
)
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupTicketRefStructure(UsageParameterRefStructure):
    """
    Type for Reference to a GROUP TICKET usage parameter.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupTicketRefStructure
    """

    name_of_ref_class: NameOfClassGroupTicketRefStructureType = field(
        default=NameOfClassGroupTicketRefStructureType.GROUP_TICKET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
