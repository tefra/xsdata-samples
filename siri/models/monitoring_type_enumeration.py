from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class MonitoringTypeEnumeration(StrEnum):
    """
    Allowed values for the types of monitoring: automatic or manual -
    describing the hardware transducer (video, GPS/Radio, in-road sensors,
    etc.) doesn't seeme useful for SIRI.
    """

    UNKNOWN = "unknown"
    MANUAL = "manual"
    AUTOMATIC = "automatic"
