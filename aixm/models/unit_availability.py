from __future__ import annotations

from dataclasses import dataclass

from aixm.models.unit_availability_type import UnitAvailabilityType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UnitAvailability(UnitAvailabilityType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
