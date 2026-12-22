from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_place_ref import StopPlaceRef
from siri.models.stop_point_ref import StopPointRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopRefs:
    stop_point_ref: list[StopPointRef] = field(
        default_factory=list,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "sequence": 1,
        },
    )
    stop_place_ref: list[StopPlaceRef] = field(
        default_factory=list,
        metadata={
            "name": "StopPlaceRef",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
            "sequence": 1,
        },
    )
