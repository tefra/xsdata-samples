from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_procedure_distance_type import CodeProcedureDistanceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachDistanceTableType(AbstractAixmobjectType):
    starting_measurement_point: CodeProcedureDistanceType | None = field(
        default=None,
        metadata={
            "name": "startingMeasurementPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    value_hat: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "valueHAT",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    ending_measurement_point: CodeProcedureDistanceType | None = field(
        default=None,
        metadata={
            "name": "endingMeasurementPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    distance: ValDistanceType | None = field(
        default=None,
        metadata={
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
    extension: list[ApproachDistanceTableType.Extension] = field(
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
