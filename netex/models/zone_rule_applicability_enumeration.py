from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ZoneRuleApplicabilityEnumeration(StrEnum):
    """
    Allowed values for ZONE rule applicability. +v1.2.2.
    """

    INSIDE = "inside"
    OUTSIDE = "outside"
