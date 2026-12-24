from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.runway_declared_distance_value import (
    RunwayDeclaredDistanceValue,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayDeclaredDistanceValuePropertyType(AbstractAixmpropertyType):
    runway_declared_distance_value: RunwayDeclaredDistanceValue | None = field(
        metadata={
            "name": "RunwayDeclaredDistanceValue",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
