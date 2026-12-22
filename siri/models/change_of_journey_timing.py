from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.change_of_journey_timing_type_enumeration import (
    ChangeOfJourneyTimingTypeEnumeration,
)
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.relative_time import RelativeTime
from siri.models.timed_calls import TimedCalls

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ChangeOfJourneyTiming:
    """
    :ivar dated_vehicle_journey_ref:
    :ivar type_of_change: Type/reason for the change (respacing,
        resorption, etc.)
    :ivar relative_time: Changes to subsequent Calls can be applied
        using different change models. MINIMAL, LINEAR, STATISTIC
    :ivar timed_calls:
    """

    dated_vehicle_journey_ref: FramedVehicleJourneyRefStructure = field(
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    type_of_change: ChangeOfJourneyTimingTypeEnumeration = field(
        metadata={
            "name": "TypeOfChange",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    relative_time: RelativeTime | None = field(
        default=None,
        metadata={
            "name": "RelativeTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    timed_calls: TimedCalls | None = field(
        default=None,
        metadata={
            "name": "TimedCalls",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
