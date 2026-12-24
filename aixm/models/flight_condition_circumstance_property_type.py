from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.flight_condition_circumstance import (
    FlightConditionCircumstance,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightConditionCircumstancePropertyType(AbstractAixmpropertyType):
    flight_condition_circumstance: FlightConditionCircumstance | None = field(
        metadata={
            "name": "FlightConditionCircumstance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
