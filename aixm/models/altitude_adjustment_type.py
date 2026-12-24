from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_altitude_adjustment_type import (
    CodeAltitudeAdjustmentType,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AltitudeAdjustmentType(AbstractAixmobjectType):
    altitude_adjustment_type: CodeAltitudeAdjustmentType | None = field(
        default=None,
        metadata={
            "name": "altitudeAdjustmentType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    primary_alternate_minimum: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "primaryAlternateMinimum",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    altitude_adjustment: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "altitudeAdjustment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    local_remote_code: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "localRemoteCode",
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
    extension: list[AltitudeAdjustmentType.Extension] = field(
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
