from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.distance import Distance
from aixm.models.length import Length
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class LengthPropertyType:
    class Meta:
        name = "Length_PropertyType"

    distance_or_length: Distance | Length | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Distance",
                    "type": Distance,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
                {
                    "name": "Length",
                    "type": Length,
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
