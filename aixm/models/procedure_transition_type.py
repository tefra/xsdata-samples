from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_designated_point_designator_type import (
    CodeDesignatedPointDesignatorType,
)
from aixm.models.code_procedure_phase_type import CodeProcedurePhaseType
from aixm.models.curve_property_type_2 import CurvePropertyType2
from aixm.models.landing_takeoff_area_collection_property_type import (
    LandingTakeoffAreaCollectionPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.procedure_transition_leg_property_type import (
    ProcedureTransitionLegPropertyType,
)
from aixm.models.text_instruction_type import TextInstructionType
from aixm.models.val_bearing_type import ValBearingType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ProcedureTransitionType(AbstractAixmobjectType):
    transition_id: CodeDesignatedPointDesignatorType | None = field(
        default=None,
        metadata={
            "name": "transitionId",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeProcedurePhaseType | None = field(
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
    vector_heading: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "vectorHeading",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    departure_runway_transition: (
        LandingTakeoffAreaCollectionPropertyType | None
    ) = field(
        default=None,
        metadata={
            "name": "departureRunwayTransition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    trajectory: CurvePropertyType2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    transition_leg: list[ProcedureTransitionLegPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "transitionLeg",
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
    extension: list[ProcedureTransitionType.Extension] = field(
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
