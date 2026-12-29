from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_date_group_item import CtDateGroupItem
from ooxml.models.ct_filter import CtFilter
from ooxml.models.st_calendar_type import StCalendarType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFilters:
    class Meta:
        name = "CT_Filters"

    filter: list[CtFilter] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    date_group_item: list[CtDateGroupItem] = field(
        default_factory=list,
        metadata={
            "name": "dateGroupItem",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    blank: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    calendar_type: StCalendarType = field(
        default=StCalendarType.NONE,
        metadata={
            "name": "calendarType",
            "type": "Attribute",
        },
    )
