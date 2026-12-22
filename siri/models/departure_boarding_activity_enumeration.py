from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class DepartureBoardingActivityEnumeration(StrEnum):
    """
    Allowed types activity for Boarding.

    :cvar BOARDING:
    :cvar NO_BOARDING:
    :cvar PASS_THRU:
    :cvar JOURNEY_RELATION_RESTRICTED: Restricts boarding so that it is
        only permitted when the passenger is interchanging from a
        journey explicitly referenced in a JourneyRelation.
    """

    BOARDING = "boarding"
    NO_BOARDING = "noBoarding"
    PASS_THRU = "passThru"
    JOURNEY_RELATION_RESTRICTED = "journeyRelationRestricted"
