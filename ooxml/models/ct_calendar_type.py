from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_calendar_type import StCalendarType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtCalendarType:
    class Meta:
        name = "CT_CalendarType"

    val: StCalendarType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
