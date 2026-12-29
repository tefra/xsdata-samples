from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TemplateVehicleJourneyTypeEnumeration(StrEnum):
    """
    Allowed values for TEMPLATE VEHICLE JOURNEY type.

    Attributes:
        HEADWAY: INTERCHANGE is considered a possible connection between
            journeys.
        RHYTHMIC: INTERCHANGE is advertised to public as a possible
            connection between journeys.
        OTHER:
    """

    HEADWAY = "headway"
    RHYTHMIC = "rhythmic"
    OTHER = "other"
