from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class PersistencyDeleteStrategyEnumSimple(StrEnum):
    """
    :cvar DELETE_OLDEST: Delete the oldest file when a new file would
        exceed the configured threshold for the maximum number of files
    :cvar KEEP_AND_FAIL: Report error if the configured maximum number
        of files is exceeded
    """

    DELETE_OLDEST = "DELETE-OLDEST"
    KEEP_AND_FAIL = "KEEP-AND-FAIL"
