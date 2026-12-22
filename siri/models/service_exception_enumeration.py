from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ServiceExceptionEnumeration(StrEnum):
    """
    Classification of the service exception.

    :cvar BEFORE_FIRST_JOURNEY: No transport services returned because
        currently before first journey of day.
    :cvar AFTER_LAST_JOURNEY: No transport services returned because
        currently after first journey of day.
    :cvar NO_SERVICE_TODAY: No transport services returned because no
        services today.
    :cvar TRANSPORT_TEMPORARILY_SUSPENDED: No transport services
        returned because services currently suspended.
    :cvar TRANSPORT_LONGTERM_SUSPENDED: No transport services returned
        because prolonged suspension of services.
    :cvar TRANSPORT_SEVERLY_DISRUPTED: Transport services returned
        subject to severe disruptions.
    :cvar REALTIME_DATA_NOT_AVAILABLE: No transport services returned
        because real-time services not available.
    :cvar REALTIME_DATA_AVAILABLE:
    """

    BEFORE_FIRST_JOURNEY = "beforeFirstJourney"
    AFTER_LAST_JOURNEY = "afterLastJourney"
    NO_SERVICE_TODAY = "noServiceToday"
    TRANSPORT_TEMPORARILY_SUSPENDED = "transportTemporarilySuspended"
    TRANSPORT_LONGTERM_SUSPENDED = "transportLongtermSuspended"
    TRANSPORT_SEVERLY_DISRUPTED = "transportSeverlyDisrupted"
    REALTIME_DATA_NOT_AVAILABLE = "realtimeDataNotAvailable"
    REALTIME_DATA_AVAILABLE = "realtimeDataAvailable"
