from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from siri.models.aimed_flexible_area import AimedFlexibleArea
from siri.models.aimed_flexible_area_ref import AimedFlexibleAreaRef
from siri.models.aimed_location_name import AimedLocationName
from siri.models.boarding_position_ref_structure_2 import (
    BoardingPositionRefStructure2,
)
from siri.models.flexible_area_ref_structure import FlexibleAreaRefStructure
from siri.models.flexible_area_structure import FlexibleAreaStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.quay_ref_structure_2 import QuayRefStructure2
from siri.models.quay_type import QuayType

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopAssignmentStructure:
    """
    Type for assignment of a SCHEDULED STOP POINT to a physical location,
    in particular to a QUAY or BOARDING POSITION. (since SIRI 2.0).

    :ivar choice:
    :ivar aimed_flexible_area:
    :ivar aimed_flexible_area_ref:
    :ivar aimed_location_name:
    :ivar expected_flexible_area: Area that encompasses the expected
        flexible stop locations according to the real-time prediction.
    :ivar expected_flexible_area_ref:
    :ivar expected_location_name: Name or description (e.g. address) of
        the expected location or flexible area.
    :ivar actual_flexible_area: Area that encompasses the actually
        recorded flexible stop locations.
    :ivar actual_flexible_area_ref:
    :ivar actual_location_name: Name or description (e.g. address) of
        the actually recorded location or flexible area.
    """

    choice: list[
        StopAssignmentStructure.AimedQuayRef
        | StopAssignmentStructure.AimedQuayName
        | StopAssignmentStructure.ExpectedQuayRef
        | StopAssignmentStructure.ExpectedQuayName
        | StopAssignmentStructure.ActualQuayRef
        | StopAssignmentStructure.ActualQuayName
        | QuayType
        | StopAssignmentStructure.AimedBoardingPositionRef
        | StopAssignmentStructure.AimedBoardingPositionName
        | StopAssignmentStructure.ExpectedBoardingPositionRef
        | StopAssignmentStructure.ExpectedBoardingPositionName
        | StopAssignmentStructure.ActualBoardingPositionRef
        | StopAssignmentStructure.ActualBoardingPositionName
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AimedQuayRef",
                    "type": ForwardRef("StopAssignmentStructure.AimedQuayRef"),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AimedQuayName",
                    "type": ForwardRef(
                        "StopAssignmentStructure.AimedQuayName"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedQuayRef",
                    "type": ForwardRef(
                        "StopAssignmentStructure.ExpectedQuayRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedQuayName",
                    "type": ForwardRef(
                        "StopAssignmentStructure.ExpectedQuayName"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ActualQuayRef",
                    "type": ForwardRef(
                        "StopAssignmentStructure.ActualQuayRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ActualQuayName",
                    "type": ForwardRef(
                        "StopAssignmentStructure.ActualQuayName"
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
                    "type": ForwardRef(
                        "StopAssignmentStructure.AimedBoardingPositionRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "AimedBoardingPositionName",
                    "type": ForwardRef(
                        "StopAssignmentStructure.AimedBoardingPositionName"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedBoardingPositionRef",
                    "type": ForwardRef(
                        "StopAssignmentStructure.ExpectedBoardingPositionRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ExpectedBoardingPositionName",
                    "type": ForwardRef(
                        "StopAssignmentStructure.ExpectedBoardingPositionName"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ActualBoardingPositionRef",
                    "type": ForwardRef(
                        "StopAssignmentStructure.ActualBoardingPositionRef"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ActualBoardingPositionName",
                    "type": ForwardRef(
                        "StopAssignmentStructure.ActualBoardingPositionName"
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
    expected_flexible_area: FlexibleAreaStructure | None = field(
        default=None,
        metadata={
            "name": "ExpectedFlexibleArea",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_flexible_area_ref: FlexibleAreaRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExpectedFlexibleAreaRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    expected_location_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ExpectedLocationName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    actual_flexible_area: FlexibleAreaStructure | None = field(
        default=None,
        metadata={
            "name": "ActualFlexibleArea",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    actual_flexible_area_ref: FlexibleAreaRefStructure | None = field(
        default=None,
        metadata={
            "name": "ActualFlexibleAreaRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    actual_location_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ActualLocationName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class AimedQuayRef(QuayRefStructure2):
        pass

    @dataclass(kw_only=True)
    class AimedQuayName(NaturalLanguageStringStructure):
        pass

    @dataclass(kw_only=True)
    class ExpectedQuayRef(QuayRefStructure2):
        pass

    @dataclass(kw_only=True)
    class ExpectedQuayName(NaturalLanguageStringStructure):
        pass

    @dataclass(kw_only=True)
    class ActualQuayRef(QuayRefStructure2):
        pass

    @dataclass(kw_only=True)
    class ActualQuayName(NaturalLanguageStringStructure):
        pass

    @dataclass(kw_only=True)
    class AimedBoardingPositionRef(BoardingPositionRefStructure2):
        pass

    @dataclass(kw_only=True)
    class AimedBoardingPositionName(NaturalLanguageStringStructure):
        pass

    @dataclass(kw_only=True)
    class ExpectedBoardingPositionRef(BoardingPositionRefStructure2):
        pass

    @dataclass(kw_only=True)
    class ExpectedBoardingPositionName(NaturalLanguageStringStructure):
        pass

    @dataclass(kw_only=True)
    class ActualBoardingPositionRef(BoardingPositionRefStructure2):
        pass

    @dataclass(kw_only=True)
    class ActualBoardingPositionName(NaturalLanguageStringStructure):
        pass
