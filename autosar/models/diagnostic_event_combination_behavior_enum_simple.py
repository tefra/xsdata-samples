from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticEventCombinationBehaviorEnumSimple(StrEnum):
    """
    :cvar EVENT_COMBINATION_ON_RETRIEVAL: Event combination on retrieval
        is used to combine events. For each event an individual event
        memory entry is created, while reporting the data via UDS, the
        data is combined.
    :cvar EVENT_COMBINATION_ON_STORAGE: Event combination on storage is
        used to combine events. Only one memory entry exists for each
        DTC which is also reported via UDS.
    """

    EVENT_COMBINATION_ON_RETRIEVAL = "EVENT-COMBINATION-ON-RETRIEVAL"
    EVENT_COMBINATION_ON_STORAGE = "EVENT-COMBINATION-ON-STORAGE"
