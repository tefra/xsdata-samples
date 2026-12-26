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
    :ivar stop_point_ref_or_stop_place_ref_or_arbitrary_point:
    :ivar quay_ref: Reference to a QUAY
    :ivar timing_point:
    :ivar reserved_from_date_time: Stop point is not available before
        this time.
    :ivar reserved_upto_date_time: Stop point is not available from this
        time.
    """

    stop_point_ref_or_stop_place_ref_or_arbitrary_point: (
        StopPointRef | StopPlaceRef | LocationStructure | None
    ) = field(
        default=None,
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
                {
                    "name": "arbitraryPoint",
                    "type": LocationStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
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
