from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class VehicleEquipmentEnumExtensionType(StrEnum):
    DIPPED_HEADLIGHTS_IN_USE = "dippedHeadlightsInUse"
    ELECTRONIC_TOLL_EQUIPMENT = "electronicTollEquipment"
    FILTER_IN_USE = "filterInUse"
    SPEED_LIMITER_IN_USE = "speedLimiterInUse"
    STUDDED_TYRES_IN_USE = "studdedTyresInUse"
    WEELCHAIR_SYSTEM = "weelchairSystem"
