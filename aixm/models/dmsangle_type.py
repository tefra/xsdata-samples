from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.decimal_minutes import DecimalMinutes
from aixm.models.degrees import Degrees
from aixm.models.minutes import Minutes
from aixm.models.seconds import Seconds

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DmsangleType:
    class Meta:
        name = "DMSAngleType"

    degrees: Degrees = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    decimal_minutes_or_minutes_or_seconds: list[
        DecimalMinutes | Minutes | Seconds
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "decimalMinutes",
                    "type": DecimalMinutes,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "minutes",
                    "type": Minutes,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "seconds",
                    "type": Seconds,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
            "max_occurs": 2,
        },
    )
