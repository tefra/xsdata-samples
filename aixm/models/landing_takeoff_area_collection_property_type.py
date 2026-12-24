from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.landing_takeoff_area_collection import (
    LandingTakeoffAreaCollection,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class LandingTakeoffAreaCollectionPropertyType(AbstractAixmpropertyType):
    landing_takeoff_area_collection: LandingTakeoffAreaCollection | None = (
        field(
            metadata={
                "name": "LandingTakeoffAreaCollection",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
