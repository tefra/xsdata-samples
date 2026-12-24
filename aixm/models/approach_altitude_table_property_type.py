from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.approach_altitude_table import ApproachAltitudeTable

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachAltitudeTablePropertyType(AbstractAixmpropertyType):
    approach_altitude_table: ApproachAltitudeTable | None = field(
        metadata={
            "name": "ApproachAltitudeTable",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
