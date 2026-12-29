from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class FareBasisEnumeration(StrEnum):
    """
    Allowed values for Fare Basis.
    """

    ROUTE = "route"
    DISTANCE = "distance"
