from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class PredictabilityEnumeration(StrEnum):
    """
    Values for Predictability Status.
    """

    PLANNED = "planned"
    UNPLANNED = "unplanned"
    ALL = "all"
