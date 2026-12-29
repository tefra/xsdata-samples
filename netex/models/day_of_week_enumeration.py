from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class DayOfWeekEnumeration(StrEnum):
    """
    Allowed values for day of the week.

    Attributes:
        MONDAY:
        TUESDAY:
        WEDNESDAY:
        THURSDAY:
        FRIDAY:
        SATURDAY:
        SUNDAY:
        EVERYDAY:
        WEEKDAYS: In western countries means Monday to Friday. A better
            way to model this is with a Name or Description on a parent
            element such as AvailabilityCondition. DEPRECATED -v2.0
        WEEKEND: In western countries means Saturday and Sunday. A
            better way to model this is with a Name or Description on a
            parent element such as AvailabilityCondition. DEPRECATED
            -v2.0
        NONE:
    """

    MONDAY = "Monday"
    TUESDAY = "Tuesday"
    WEDNESDAY = "Wednesday"
    THURSDAY = "Thursday"
    FRIDAY = "Friday"
    SATURDAY = "Saturday"
    SUNDAY = "Sunday"
    EVERYDAY = "Everyday"
    WEEKDAYS = "Weekdays"
    WEEKEND = "Weekend"
    NONE = "none"
