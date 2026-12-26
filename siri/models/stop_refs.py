from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_place_ref import StopPlaceRef
from siri.models.stop_point_ref import StopPointRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopRefs:
    stop_point_ref_or_stop_place_ref: list[StopPointRef | StopPlaceRef] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "StopPointRef",
                        "type": StopPointRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "StopPlaceRef",
                        "type": StopPlaceRef,
                        "namespace": "http://www.ifopt.org.uk/ifopt",
                    },
                ),
                "min_occurs": 1,
            },
        )
    )
