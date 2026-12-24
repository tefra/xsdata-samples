from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCallRefStructureType(StrEnum):
    CALL = "Call"
    MONITORED_CALL = "MonitoredCall"
    ONWARD_CALL = "OnwardCall"
    PREVIOUS_CALL = "PreviousCall"
