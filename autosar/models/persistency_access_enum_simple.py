from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class PersistencyAccessEnumSimple(StrEnum):
    """
    :cvar READ: Access to persistent data is read-only.
    :cvar READ_WRITE: Persistent data can both be written and read.
    :cvar WRITE: Access to persistent data is write-only.
    :cvar WRITE_ONLY_ONCE: The elements of this storage are prevented
        from being changed after first initialization.
    """

    READ = "READ"
    READ_WRITE = "READ-WRITE"
    WRITE = "WRITE"
    WRITE_ONLY_ONCE = "WRITE-ONLY-ONCE"
