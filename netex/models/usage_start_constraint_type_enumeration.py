from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class UsageStartConstraintTypeEnumeration(StrEnum):
    """
    Allowed values for Usage Validity Period Start constraint.

    Attributes:
        VARIABLE: Validity start date can be chosen by user.
        FIXED: Validity start date is constrained. For a pass to certain
            days of week, month or year. For a trip to a specific train.
        FIXED_WINDOW: Validity start date for a trip is constrained
            relative to start of booked service, eg may catch previous
            train as well.
    """

    VARIABLE = "variable"
    FIXED = "fixed"
    FIXED_WINDOW = "fixedWindow"
