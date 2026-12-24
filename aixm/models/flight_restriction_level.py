from __future__ import annotations

from dataclasses import dataclass

from aixm.models.flight_restriction_level_type import (
    FlightRestrictionLevelType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRestrictionLevel(FlightRestrictionLevelType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
