from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassInfrastructureLinkRestrictionRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    InfrastructureLinkRestriction.
    """

    MEETING_RESTRICTION = "MeetingRestriction"
    RESTRICTED_MANOEUVRE = "RestrictedManoeuvre"
