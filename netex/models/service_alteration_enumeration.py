from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ServiceAlterationEnumeration(StrEnum):
    """
    Allowed values for Service Alteration.

    Attributes:
        EXTRA_JOURNEY: Additional Service that was not in scheduled
            timetable.
        CANCELLATION: Service in planned timetable that has been
            cancelled.
        PROVISIONAL: Provisional service that has not yet been firmly
            scheduled for the timetable. +v2.0
        PLANNED: Planned service in the scheduled timetable.
        REPLACED: Planned service that has been replaced with another
            journey.
    """

    EXTRA_JOURNEY = "extraJourney"
    CANCELLATION = "cancellation"
    PROVISIONAL = "provisional"
    PLANNED = "planned"
    REPLACED = "replaced"
