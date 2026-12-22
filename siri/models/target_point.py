from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.location_structure import LocationStructure
from siri.models.quay_ref_structure_1 import QuayRefStructure1
from siri.models.stop_place_ref import StopPlaceRef
from siri.models.stop_point_ref import StopPointRef
from siri.models.timing_point import TimingPoint

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TargetPoint:
    """
    :ivar stop_point_ref:
    :ivar stop_place_ref:
    :ivar arbitrary_point: Current geospatial location of VEHICLE.
        Measured to front of vehicle.
    :ivar quay_ref: Reference to a QUAY
    :ivar timing_point:
    """

    stop_point_ref: StopPointRef | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_ref: StopPlaceRef | None = field(
        default=None,
        metadata={
            "name": "StopPlaceRef",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    arbitrary_point: LocationStructure | None = field(
        default=None,
        metadata={
            "name": "arbitraryPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    quay_ref: QuayRefStructure1 | None = field(
        default=None,
        metadata={
            "name": "QuayRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    timing_point: TimingPoint | None = field(
        default=None,
        metadata={
            "name": "TimingPoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
