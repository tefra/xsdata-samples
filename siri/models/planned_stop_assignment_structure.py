from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from siri.models.aimed_flexible_area import AimedFlexibleArea
from siri.models.aimed_flexible_area_ref import AimedFlexibleAreaRef
from siri.models.aimed_location_name import AimedLocationName
from siri.models.boarding_position_ref_structure_2 import (
    BoardingPositionRefStructure2,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.quay_ref_structure_2 import QuayRefStructure2
from siri.models.quay_type import QuayType

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PlannedStopAssignmentStructure:
    """
    Type for assignment of a SCHEDULED STOP POINT to a physical location,
    in particular to a QUAY or BOARDING POSITION, according to the planned
    timetable. (since SIRI 2.0).
    """

    choice: list[
        QuayRefStructure2
        | PlannedStopAssignmentStructure.AimedQuayName
        | QuayType
        | BoardingPositionRefStructure2
        | PlannedStopAssignmentStructure.AimedBoardingPositionName
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AimedQuayRef",
                    "type": QuayRefStructure2,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AimedQuayName",
                    "type": ForwardRef(
                        "PlannedStopAssignmentStructure.AimedQuayName"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "QuayType",
                    "type": QuayType,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AimedBoardingPositionRef",
                    "type": BoardingPositionRefStructure2,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AimedBoardingPositionName",
                    "type": ForwardRef(
                        "PlannedStopAssignmentStructure.AimedBoardingPositionName"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    aimed_flexible_area: AimedFlexibleArea | None = field(
        default=None,
        metadata={
            "name": "AimedFlexibleArea",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_flexible_area_ref: AimedFlexibleAreaRef | None = field(
        default=None,
        metadata={
            "name": "AimedFlexibleAreaRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_location_name: list[AimedLocationName] = field(
        default_factory=list,
        metadata={
            "name": "AimedLocationName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class AimedQuayName(NaturalLanguageStringStructure):
        pass

    @dataclass(kw_only=True)
    class AimedBoardingPositionName(NaturalLanguageStringStructure):
        pass
