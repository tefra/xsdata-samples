from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DriverTypeFeeBasisEnumeration(StrEnum):
    """
    Allowed values for DROVER FEE BASIS Type.
    """

    FREE = "free"
    PER_ADDTIONAL_DRIVER = "perAddtionalDriver"
    OTHER = "other"
