from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ArrivalBoardingActivityEnumeration(StrEnum):
    """
    Allowed types activity for Alighting.

    :cvar ALIGHTING:
    :cvar NO_ALIGHTING:
    :cvar PASS_THRU:
    :cvar JOURNEY_RELATION_RESTRICTED: Restricts alighting so that it is
        only permitted when the passenger is interchanging to a journey
        explicitly referenced in a JourneyRelation.
    """

    ALIGHTING = "alighting"
    NO_ALIGHTING = "noAlighting"
    PASS_THRU = "passThru"
    JOURNEY_RELATION_RESTRICTED = "journeyRelationRestricted"
