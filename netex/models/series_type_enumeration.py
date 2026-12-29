from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SeriesTypeEnumeration(StrEnum):
    """
    Allowed values for SERIES CONSTRAINT type.
    """

    STATION_TO_STATION = "stationToStation"
    ORIGIN_TO_BORDER = "originToBorder"
    BORDER_TO_DESTINATION = "borderToDestination"
    BORDER = "border"
    TRANSIT = "transit"
    ZONE_TO_ZONE = "zoneToZone"
