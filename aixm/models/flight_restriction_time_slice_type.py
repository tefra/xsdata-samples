from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_flight_restriction_designator_type import (
    CodeFlightRestrictionDesignatorType,
)
from aixm.models.code_flight_restriction_type import CodeFlightRestrictionType
from aixm.models.flight_condition_combination_type import (
    FlightConditionCombinationPropertyType,
)
from aixm.models.flight_restriction_route_property_type import (
    FlightRestrictionRoutePropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.text_instruction_type import TextInstructionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRestrictionTimeSliceType(AbstractAixmtimeSliceType):
    designator: CodeFlightRestrictionDesignatorType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeFlightRestrictionType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    instruction: TextInstructionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    flight: FlightConditionCombinationPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    regulated_route: list[FlightRestrictionRoutePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "regulatedRoute",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[FlightRestrictionTimeSliceType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
