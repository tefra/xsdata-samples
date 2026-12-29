from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class StopUseConstraintEnumeration(StrEnum):
    """
    Allowed values for Stop use constraint.
    """

    ARRIVING = "arriving"
    DEPARTING = "departing"
    PASSING_THROUGH = "passingThrough"
