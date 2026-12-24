from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class EntranceSettingEnumeration(StrEnum):
    OPEN = "open"
    SHUT = "shut"
    LOCKED_SHUT = "lockedShut"
    OPEN_WHEN_LOADING = "openWhenLoading"
