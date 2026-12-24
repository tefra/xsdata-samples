from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.time_ordinal_era_type import TimeOrdinalEraPropertyType
from aixm.models.time_reference_system_type import TimeReferenceSystemType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeOrdinalReferenceSystemType(TimeReferenceSystemType):
    component: list[TimeOrdinalEraPropertyType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
