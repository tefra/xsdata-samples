from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class AdditionalDriverTypeEnumeration(StrEnum):
    """
    Allowed values for ADDITIONAL DRIVER Type.
    """

    NONE = "none"
    NAMED = "named"
    ANY = "any"
    OTHER = "other"
