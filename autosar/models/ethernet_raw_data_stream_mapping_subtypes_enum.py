from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class EthernetRawDataStreamMappingSubtypesEnum(StrEnum):
    ETHERNET_RAW_DATA_STREAM_CLIENT_MAPPING = (
        "ETHERNET-RAW-DATA-STREAM-CLIENT-MAPPING"
    )
    ETHERNET_RAW_DATA_STREAM_MAPPING = "ETHERNET-RAW-DATA-STREAM-MAPPING"
    ETHERNET_RAW_DATA_STREAM_SERVER_MAPPING = (
        "ETHERNET-RAW-DATA-STREAM-SERVER-MAPPING"
    )
