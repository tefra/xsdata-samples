from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LanguageUseEnumeration(StrEnum):
    """
    Enumeration of Uses of language.
    """

    NORMALLY_USED = "normallyUsed"
    UNDERSTOOD = "understood"
    NATIVE = "native"
    SPOKEN = "spoken"
    WRITTEN = "written"
    READ = "read"
    OTHER = "other"
    ALL_USES = "allUses"
