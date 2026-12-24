from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airport_heliport_usage import AirportHeliportUsage
from aixm.models.apron_area_usage import ApronAreaUsage
from aixm.models.manoeuvring_area_usage import ManoeuvringAreaUsage

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UsageConditionPropertyType(AbstractAixmpropertyType):
    manoeuvring_area_usage_or_apron_area_usage_or_airport_heliport_usage: (
        ManoeuvringAreaUsage | ApronAreaUsage | AirportHeliportUsage | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ManoeuvringAreaUsage",
                    "type": ManoeuvringAreaUsage,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronAreaUsage",
                    "type": ApronAreaUsage,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportUsage",
                    "type": AirportHeliportUsage,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
            ),
        },
    )
