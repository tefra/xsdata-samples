from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmfeature_type import AbstractAixmfeatureType
from aixm.models.navigation_area_restriction_time_slice_property_type import (
    NavigationAreaRestrictionTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavigationAreaRestrictionType(AbstractAixmfeatureType):
    time_slice: list[NavigationAreaRestrictionTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
