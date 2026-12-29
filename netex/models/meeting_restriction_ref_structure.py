from __future__ import annotations

from dataclasses import dataclass, field

from .infrastructure_link_restriction_ref_structure import (
    InfrastructureLinkRestrictionRefStructure,
)
from .name_of_class_meeting_restriction_ref_structure_type import (
    NameOfClassMeetingRestrictionRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MeetingRestrictionRefStructure(
    InfrastructureLinkRestrictionRefStructure
):
    """
    Type for Reference to a MEETING RESTRICTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MeetingRestrictionRefStructure
    """

    name_of_ref_class: NameOfClassMeetingRestrictionRefStructureType = field(
        default=NameOfClassMeetingRestrictionRefStructureType.MEETING_RESTRICTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
