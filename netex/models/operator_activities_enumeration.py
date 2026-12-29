from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class OperatorActivitiesEnumeration(StrEnum):
    """
    Allowed values for Operator Activities.
    """

    PASSENGER = "passenger"
    FREIGHT = "freight"
    INFRASTRUCTURE = "infrastructure"
    OTHER = "other"
