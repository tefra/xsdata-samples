from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LegalStatusEnumeration(StrEnum):
    BINDING = "binding"
    NON_BINDING = "nonBinding"
