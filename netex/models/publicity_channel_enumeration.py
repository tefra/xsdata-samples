from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PublicityChannelEnumeration(StrEnum):
    """
    Allowed values for Publicity Channel.

    Attributes:
        ALL: INTERCHANGE is considered a possible connection between
            journeys.
        PRINTED_MEDIA: INTERCHANGE is advertised to public as a possible
            connection between journeys.
        DYNAMIC_MEDIA: INTERCHANGE is actively managed as a possible
            connection between journeys and passengers are informed of
            real-time alterations.
        NONE:
    """

    ALL = "all"
    PRINTED_MEDIA = "printedMedia"
    DYNAMIC_MEDIA = "dynamicMedia"
    NONE = "none"
