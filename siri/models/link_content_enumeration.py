from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class LinkContentEnumeration(StrEnum):
    """
    Values for image content.
    """

    TIMETABLE = "timetable"
    RELATED_SITE = "relatedSite"
    DETAILS = "details"
    ADVICE = "advice"
    OTHER = "other"
