from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class TrainSizeEnumeration(StrEnum):
    """
    Allowed values for TRAIN SIZE. (since SIRI 2.1).
    """

    NORMAL = "normal"
    SHORT = "short"
    LONG = "long"
