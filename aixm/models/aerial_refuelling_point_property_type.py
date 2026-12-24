from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.aerial_refuelling_point import AerialRefuellingPoint

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingPointPropertyType(AbstractAixmpropertyType):
    aerial_refuelling_point: AerialRefuellingPoint | None = field(
        metadata={
            "name": "AerialRefuellingPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
