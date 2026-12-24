from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticOccurrenceCounterProcessingEnumSimple(StrEnum):
    """
    :cvar CONFIRMED_DTC_BIT: The occurrence counter is incremented when
        TestFailed bit transitions from 0 to 1 if the fault confirmation
        was successful (ConfirmedDTC bit is already set).
    :cvar TEST_FAILED_BIT: The occurrence counter is incremented when
        TestFailed bit transitions from 0 to 1 (and the fault
        confirmation is not considered).
    """

    CONFIRMED_DTC_BIT = "CONFIRMED-DTC-BIT"
    TEST_FAILED_BIT = "TEST-FAILED-BIT"
