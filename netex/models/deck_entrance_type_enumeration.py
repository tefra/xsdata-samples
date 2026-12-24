from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DeckEntranceTypeEnumeration(StrEnum):
    EXTERNAL = "external"
    COMMUNICATING = "communicating"
    INTERNAL = "internal"
