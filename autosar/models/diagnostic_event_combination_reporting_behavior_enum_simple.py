from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticEventCombinationReportingBehaviorEnumSimple(StrEnum):
    """
    :cvar REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST: The reporting
        order for event combination on retrieval is the chronological
        storage order of the events
    :cvar REPORTING_IN_CHRONOLOGICAL_ORDER_OLDEST_FIRST: The reporting
        order for event combination on retrieval is the chronological
        storage order of the events
    """

    REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST = (
        "REPORTING-IN-CHRONLOGICAL-ORDER-OLDEST-FIRST"
    )
    REPORTING_IN_CHRONOLOGICAL_ORDER_OLDEST_FIRST = (
        "REPORTING-IN-CHRONOLOGICAL-ORDER-OLDEST-FIRST"
    )
