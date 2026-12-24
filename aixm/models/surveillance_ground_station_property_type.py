from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.surveillance_ground_station import SurveillanceGroundStation

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurveillanceGroundStationPropertyType(AbstractAixmpropertyType):
    surveillance_ground_station: SurveillanceGroundStation | None = field(
        metadata={
            "name": "SurveillanceGroundStation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
