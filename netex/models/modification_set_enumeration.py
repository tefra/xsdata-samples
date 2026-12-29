from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ModificationSetEnumeration(StrEnum):
    """
    Classification of modification as addition, deletion, revision or delta
    only.

    Enumerated value.

    Attributes:
        ALL: This includes definitions of one or more new entities.
        CHANGES_ONLY: This is just the modifications (addition,
            revision, deletion); entities which are unchanged are
            omitted.
    """

    ALL = "all"
    CHANGES_ONLY = "changesOnly"
