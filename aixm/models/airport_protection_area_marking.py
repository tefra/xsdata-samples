from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_protection_area_marking_type import (
    AirportProtectionAreaMarkingType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportProtectionAreaMarking(AirportProtectionAreaMarkingType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
