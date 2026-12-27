from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class TdEventOccurrenceExpressionFunctionEnumSimple(StrEnum):
    """
    :cvar COMPLEXEVENT: Combines any number of atomic and complex events
        to specify a new TimingDescriptionEvent
    :cvar CONTENTFILTER: Filters occurrences of an atomic event based on
        the value of exchanged data or operation arguments
    """

    COMPLEXEVENT = "COMPLEXEVENT"
    CONTENTFILTER = "CONTENTFILTER"
