from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.approach_distance_table import ApproachDistanceTable

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachDistanceTablePropertyType(AbstractAixmpropertyType):
    approach_distance_table: ApproachDistanceTable | None = field(
        metadata={
            "name": "ApproachDistanceTable",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
