from __future__ import annotations

from dataclasses import dataclass

from aixm.models.departure_arrival_condition_type import (
    DepartureArrivalConditionType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DepartureArrivalCondition(DepartureArrivalConditionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
