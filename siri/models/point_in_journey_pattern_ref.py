from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.location_structure import LocationStructure
from siri.models.order import Order
from siri.models.quay_ref_structure_1 import QuayRefStructure1
from siri.models.stop_place_ref import StopPlaceRef
from siri.models.stop_point_ref import StopPointRef
from siri.models.timing_point import TimingPoint
from siri.models.visit_number import VisitNumber

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PointInJourneyPatternRef:
    """
    Reference to a stop point in a JOURNEY PATTERN.

    If attribute VisitCount is omitted then VisitCount = 1 is assumed.

    :ivar stop_point_ref_or_stop_place_ref_or_arbitrary_point:
    :ivar quay_ref: Reference to a QUAY
    :ivar timing_point:
    :ivar visit_number:
    :ivar order:
    """

    stop_point_ref_or_stop_place_ref_or_arbitrary_point: (
        StopPointRef | StopPlaceRef | LocationStructure
    ) = field(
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
        }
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
    visit_number: VisitNumber | None = field(
        default=None,
        metadata={
            "name": "VisitNumber",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    order: Order | None = field(
        default=None,
        metadata={
            "name": "Order",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
