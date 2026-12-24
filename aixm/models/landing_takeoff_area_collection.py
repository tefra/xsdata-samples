from __future__ import annotations

from dataclasses import dataclass

from aixm.models.landing_takeoff_area_collection_type import (
    LandingTakeoffAreaCollectionType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class LandingTakeoffAreaCollection(LandingTakeoffAreaCollectionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
