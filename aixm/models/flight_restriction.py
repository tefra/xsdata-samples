from __future__ import annotations

from dataclasses import dataclass

from aixm.models.flight_restriction_type import FlightRestrictionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRestriction(FlightRestrictionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
