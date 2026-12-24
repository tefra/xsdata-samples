from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class TrafficTypeEnumExtensionType(StrEnum):
    COMMUTER_TRAFFIC = "commuterTraffic"
    DELIVERY_TRAFFIC = "deliveryTraffic"
    EVENT_TRAFFIC = "eventTraffic"
    HAULAGE_COMPANY = "haulageCompany"
    PARK_SEARCH_TRAFFIC = "parkSearchTraffic"
    SPECIAL_TRAFFIC = "specialTraffic"
