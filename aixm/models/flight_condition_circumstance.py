from __future__ import annotations

from dataclasses import dataclass

from aixm.models.flight_condition_circumstance_type import (
    FlightConditionCircumstanceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightConditionCircumstance(FlightConditionCircumstanceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
