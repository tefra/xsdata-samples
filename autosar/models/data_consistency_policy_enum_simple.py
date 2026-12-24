from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DataConsistencyPolicyEnumSimple(StrEnum):
    """
    :cvar CONSISTENCY_MECHANISM_REQUIRED: In this case the data
        consistency is ensured by the implementation of the SwClucC
        module.
    :cvar NO_CONSISTENCY_MECHANISM: In this case the data consistency is
        not ensured by the SwClucC module. In this case it has to be
        ensured by scheduling.
    """

    CONSISTENCY_MECHANISM_REQUIRED = "CONSISTENCY-MECHANISM-REQUIRED"
    NO_CONSISTENCY_MECHANISM = "NO-CONSISTENCY-MECHANISM"
