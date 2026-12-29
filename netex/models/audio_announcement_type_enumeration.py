from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AudioAnnouncementTypeEnumeration(StrEnum):
    """
    Allowed values for AudioAnnouncements.
    """

    ON_DEMAND = "onDemand"
    AUTOMATIC = "automatic"
