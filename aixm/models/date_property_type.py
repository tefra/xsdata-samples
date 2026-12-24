from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.date import Date
from aixm.models.date_time import DateTime
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class DatePropertyType:
    class Meta:
        name = "Date_PropertyType"

    date_or_date_time: Date | DateTime | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Date",
                    "type": Date,
                    "namespace": "http://www.isotc211.org/2005/gco",
                    "nillable": True,
                },
                {
                    "name": "DateTime",
                    "type": DateTime,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
            ),
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
