from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TrainSizeEnumeration(StrEnum):
    """
    The size of a train in relative terms.
    """

    NORMAL = "normal"
    SHORT = "short"
    LONG = "long"
