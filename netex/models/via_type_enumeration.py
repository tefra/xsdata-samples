from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ViaTypeEnumeration(StrEnum):
    """
    Allowed values Classification of Via.
    """

    STOP_POINT = "stopPoint"
    NAME = "name"
    OTHER = "other"
