from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.angle_1 import Angle1
from aixm.models.distance import Distance
from aixm.models.length import Length
from aixm.models.measure_1 import Measure1
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.scale import Scale

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class MeasurePropertyType:
    class Meta:
        name = "Measure_PropertyType"

    choice: Scale | Angle1 | Distance | Length | Measure1 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Scale",
                    "type": Scale,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
                {
                    "name": "Angle",
                    "type": Angle1,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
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
                {
                    "name": "Measure",
                    "type": Measure1,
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
