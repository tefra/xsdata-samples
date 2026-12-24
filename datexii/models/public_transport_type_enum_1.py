from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


class PublicTransportTypeEnum1(StrEnum):
    FREE_PUBLIC_TRANSPORT = "freePublicTransport"
    NON_FREE_PUBLIC_TRANSPORT = "nonFreePublicTransport"
    ON_DEMAND_TRAFFIC = "onDemandTraffic"
    RAIL_REPLACEMENT_SERVICE = "railReplacementService"
    SHUTTLE_SERVICE = "shuttleService"
    EXTENDED = "_extended"
