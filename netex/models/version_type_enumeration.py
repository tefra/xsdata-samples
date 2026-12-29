from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class VersionTypeEnumeration(StrEnum):
    """
    Allowed values for Types of VERSION.
    """

    POINT = "point"
    BASELINE = "baseline"
