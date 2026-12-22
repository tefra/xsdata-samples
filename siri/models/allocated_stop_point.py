from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.location_structure import LocationStructure
from siri.models.quay_ref_structure_1 import QuayRefStructure1
from siri.models.stop_place_ref import StopPlaceRef
from siri.models.stop_point_ref import StopPointRef
from siri.models.timing_point import TimingPoint

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AllocatedStopPoint:
    """
    :ivar stop_point_ref:
    :ivar stop_place_ref:
    :ivar arbitrary_point: Current geospatial location of VEHICLE.
        Measured to front of vehicle.
    :ivar quay_ref: Reference to a QUAY
    :ivar timing_point:
    :ivar reserved_from_date_time: Stop point is not available before
        this time.
    :ivar reserved_upto_date_time: Stop point is not available from this
        time.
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
    reserved_from_date_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ReservedFromDateTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    reserved_upto_date_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ReservedUptoDateTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
