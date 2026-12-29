from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LegalStatusEnumeration(StrEnum):
    """
    Allowed values for Legal Status of a CONTRACT. +v2.0.
    """

    BINDING = "binding"
    NON_BINDING = "nonBinding"
