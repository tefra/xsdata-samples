from __future__ import annotations

from dataclasses import dataclass, field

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

    :ivar aimed_quay_ref: Physical QUAY to use according to the planned
        timetable. (since SIRI 2.0)
    :ivar aimed_quay_name: Scheduled Platform name. (since SIRI 2.0)
    :ivar quay_type:
    :ivar aimed_boarding_position_ref: Physical BOARDING POSITION to use
        according to the planned timetable. (since SIRI 2.1)
    :ivar aimed_boarding_position_name: Scheduled BOARDING POSITION
        name. (since SIRI 2.1)
    :ivar aimed_flexible_area:
    :ivar aimed_flexible_area_ref:
    :ivar aimed_location_name:
    """

    aimed_quay_ref: QuayRefStructure2 | None = field(
        default=None,
        metadata={
            "name": "AimedQuayRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_quay_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "AimedQuayName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    quay_type: QuayType | None = field(
        default=None,
        metadata={
            "name": "QuayType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_boarding_position_ref: BoardingPositionRefStructure2 | None = field(
        default=None,
        metadata={
            "name": "AimedBoardingPositionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    aimed_boarding_position_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "AimedBoardingPositionName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
