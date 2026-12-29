from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LimitedUseTypeEnumeration(StrEnum):
    """
    Allowed values for Limited use.

    Attributes:
        INTERCHANGE_ONLY: Stop may only be used for interchange, not for
            entrance or exit.
        NO_DIRECT_ROAD_ACCESS: Stop may not be reached from Road by a
            paved path.
        LONG_WALK_TO_ACCESS: Stop may only be accessed by a long (>200m)
            walk from road.
        ISOLATED: Stop is an island or ferry stop that does not connect
            to rad network.
        LIMITED_SERVICE: Stop has a very limited service.
        OTHER:
    """

    INTERCHANGE_ONLY = "interchangeOnly"
    NO_DIRECT_ROAD_ACCESS = "noDirectRoadAccess"
    LONG_WALK_TO_ACCESS = "longWalkToAccess"
    ISOLATED = "isolated"
    LIMITED_SERVICE = "limitedService"
    OTHER = "other"
