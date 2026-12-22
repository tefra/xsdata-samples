from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_place_ref import StopPlaceRef

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class StopPlaceRefsStructure:
    """
    Type for a collection of one or more references to a STOP PLACE.
    """

    stop_place_ref: list[StopPlaceRef] = field(
        default_factory=list,
        metadata={
            "name": "StopPlaceRef",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
            "min_occurs": 1,
        },
    )
