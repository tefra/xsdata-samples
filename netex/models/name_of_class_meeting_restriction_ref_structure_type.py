from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassMeetingRestrictionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    MeetingRestriction.
    """

    MEETING_RESTRICTION = "MeetingRestriction"
