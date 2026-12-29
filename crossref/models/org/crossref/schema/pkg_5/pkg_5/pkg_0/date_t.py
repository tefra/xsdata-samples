from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.date_t_media_type import (
    DateTMediaType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.day import Day
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.month import Month
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.year import Year

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class DateT:
    class Meta:
        name = "date_t"

    month: Month | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    day: Day | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        },
    )
    year: Year = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/schema/5.5.0",
        }
    )
    media_type: DateTMediaType = field(
        default=DateTMediaType.PRINT,
        metadata={
            "type": "Attribute",
        },
    )
