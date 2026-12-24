from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.departure_arrival_condition import DepartureArrivalCondition

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DepartureArrivalConditionPropertyType(AbstractAixmpropertyType):
    departure_arrival_condition: DepartureArrivalCondition | None = field(
        metadata={
            "name": "DepartureArrivalCondition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
