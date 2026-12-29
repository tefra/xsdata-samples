from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class StepConditionEnumeration(StrEnum):
    """
    Allowed values for the StepCondition.

    Attributes:
        EVEN: The staircase has regular steps, all of the same height
            and depth.
        UNEVEN: The steps are not all the same size.
        ROUGH: The steps are very different in size, some may be missing
            or steeply sloped.
    """

    EVEN = "even"
    UNEVEN = "uneven"
    ROUGH = "rough"
