from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.journey_end_structure import JourneyEndStructure
from siri.models.journey_pattern_ref_structure import (
    JourneyPatternRefStructure,
)
from siri.models.journey_start_structure import JourneyStartStructure
from siri.models.middle_call_structure import MiddleCallStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyCreation:
    """
    .

    :ivar start: Starting point of the new journey (mandatory even if it
        is the same as the one of a cloned VEHICEL JOURNEY or reference
        JOURNEY PATTERN)
    :ivar end: Only required if the created journey ends before the last
        point in the cloned vehicle journey or referenced journey
        pattern.
    :ivar cloned_vehicle_journey_ref: Reference to the VEHICLE JOURNEY
        used as model: timings are to be recalculated using the
        departure time provided in Start and using the run times of the
        referenced VEHICLE JOURNEY, all other characteristics of the
        VEHICLE JOURNEY remains identical.
    :ivar journey_pattern_ref: Reference to the JOURNEY PATTERN on which
        the newly created VEHICLE JOURNEY runs
    :ivar middle_call: Aimed Calls of the newly created VEHICLE JOURNEY
        (excluding Start, and End if it is provided)
    :ivar reinforced_vehicle_journey_ref: Reference to the VEHICLE
        JOURNEY that the newly created VEHICLE JOURNEY may reinforce
    :ivar new_journey_code: Identifier for the newly created VEHICLE
        JOURNEY
    :ivar operating_day_date: Defaults to current date
    """

    start: JourneyStartStructure = field(
        metadata={
            "name": "Start",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    end: JourneyEndStructure | None = field(
        default=None,
        metadata={
            "name": "End",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    cloned_vehicle_journey_ref: FramedVehicleJourneyRefStructure | None = (
        field(
            default=None,
            metadata={
                "name": "ClonedVehicleJourneyRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    journey_pattern_ref: JourneyPatternRefStructure | None = field(
        default=None,
        metadata={
            "name": "JourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    middle_call: list[MiddleCallStructure] = field(
        default_factory=list,
        metadata={
            "name": "MiddleCall",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    reinforced_vehicle_journey_ref: FramedVehicleJourneyRefStructure | None = (
        field(
            default=None,
            metadata={
                "name": "ReinforcedVehicleJourneyRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    new_journey_code: str = field(
        metadata={
            "name": "NewJourneyCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    operating_day_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "OperatingDayDate",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
