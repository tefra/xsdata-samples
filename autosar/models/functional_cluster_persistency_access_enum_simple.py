from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class FunctionalClusterPersistencyAccessEnumSimple(StrEnum):
    """
    :cvar READ: Functional Cluster wants to access persistency with a
        read semantics.
    :cvar READ_WRITE: Functional Cluster wants to access persistency
        with a read and write semantics.
    :cvar WRITE: Functional Cluster wants to access persistency with a
        write semantics.
    :cvar WRITE_ONLY_ONCE: The elements of this storage are prevented
        from being changed after first initialization.
    """

    READ = "READ"
    READ_WRITE = "READ-WRITE"
    WRITE = "WRITE"
    WRITE_ONLY_ONCE = "WRITE-ONLY-ONCE"
