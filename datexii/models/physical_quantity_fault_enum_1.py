from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


class PhysicalQuantityFaultEnum1(StrEnum):
    INTERMITTENT_DATA_VALUES = "intermittentDataValues"
    NO_DATA_VALUES_AVAILABLE = "noDataValuesAvailable"
    SPURIOUS_UNRELIABLE_DATA_VALUES = "spuriousUnreliableDataValues"
    UNSPECIFIED_OR_UNKNOWN_FAULT = "unspecifiedOrUnknownFault"
    OTHER = "other"
    EXTENDED = "_extended"
