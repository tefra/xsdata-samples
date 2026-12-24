from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DiagnosticResponseOnEventActionEnumSimple(StrEnum):
    """
    :cvar CLEAR: Clears the configured events.
    :cvar ON_CHANGE_OF_DATA_IDENTIFIER: Reports based on change of data
        identifier.
    :cvar ON_COMPARISON_OF_VALUES: Triggered if data condition is met
        (e.g. RPM over 5000 1/min).
    :cvar ON_DTC_STATUS_CHANGE: Reports based on change of DTC status.
    :cvar REPORT: Reports the activated events.
    :cvar REPORT_DTC_RECORD_INFORMATION_ON_DTC_STATUS_CHANGE: Reports
        the DTC record-related information based on a DTC status change.
        (Subfunction 0x09)
    :cvar REPORT_MOST_RECENT_DTC_ON_STATUS_CHANGE: Triggers the report
        of the most recent failed or confirmed DTC (Subfunction 0x08).
    :cvar START: Starts the response on event service.
    :cvar STOP: Stops the response on event service.
    """

    CLEAR = "CLEAR"
    ON_CHANGE_OF_DATA_IDENTIFIER = "ON-CHANGE-OF-DATA-IDENTIFIER"
    ON_COMPARISON_OF_VALUES = "ON-COMPARISON-OF-VALUES"
    ON_DTC_STATUS_CHANGE = "ON-DTC-STATUS-CHANGE"
    REPORT = "REPORT"
    REPORT_DTC_RECORD_INFORMATION_ON_DTC_STATUS_CHANGE = (
        "REPORT-DTC-RECORD-INFORMATION-ON-DTC-STATUS-CHANGE"
    )
    REPORT_MOST_RECENT_DTC_ON_STATUS_CHANGE = (
        "REPORT-MOST-RECENT-DTC-ON-STATUS-CHANGE"
    )
    START = "START"
    STOP = "STOP"
