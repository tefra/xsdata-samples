from __future__ import annotations

from dataclasses import dataclass

from aixm.models.manoeuvring_area_availability_type import (
    ManoeuvringAreaAvailabilityType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ManoeuvringAreaAvailability(ManoeuvringAreaAvailabilityType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
