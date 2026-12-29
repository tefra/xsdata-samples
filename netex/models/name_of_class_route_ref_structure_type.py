from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassRouteRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Route.
    """

    FLEXIBLE_ROUTE = "FlexibleRoute"
    ROUTE = "Route"
