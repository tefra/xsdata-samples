from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_date_time_grouping import StDateTimeGrouping

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDateGroupItem:
    class Meta:
        name = "CT_DateGroupItem"

    year: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    month: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    day: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    hour: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    minute: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    second: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    date_time_grouping: StDateTimeGrouping = field(
        metadata={
            "name": "dateTimeGrouping",
            "type": "Attribute",
        }
    )
