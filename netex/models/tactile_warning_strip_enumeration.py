from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TactileWarningStripEnumeration(StrEnum):
    """
    Allowed values for TactileWarningStrip.
    """

    TACTILE_STRIP_AT_BEGINNING = "tactileStripAtBeginning"
    TACTILE_STRIP_AT_END = "tactileStripAtEnd"
    TACTILE_STRIP_AT_BOTH_ENDS = "tactileStripAtBothEnds"
    NO_TACTILE_STRIP = "noTactileStrip"
    UNKNOWN = "unknown"
