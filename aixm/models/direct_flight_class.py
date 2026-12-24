from __future__ import annotations

from dataclasses import dataclass

from aixm.models.direct_flight_class_type import DirectFlightClassType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DirectFlightClass(DirectFlightClassType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
