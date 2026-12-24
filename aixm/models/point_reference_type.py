from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.angle_use_property_type import AngleUsePropertyType
from aixm.models.code_reference_role_type import CodeReferenceRoleType
from aixm.models.designated_point_property_type import (
    DesignatedPointPropertyType,
)
from aixm.models.distance_indication_property_type import (
    DistanceIndicationPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.surface_property_type_2 import SurfacePropertyType2
from aixm.models.val_distance_signed_type import ValDistanceSignedType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PointReferenceType(AbstractAixmobjectType):
    role: CodeReferenceRoleType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    prior_fix_tolerance: ValDistanceSignedType | None = field(
        default=None,
        metadata={
            "name": "priorFixTolerance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    post_fix_tolerance: ValDistanceSignedType | None = field(
        default=None,
        metadata={
            "name": "postFixTolerance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    point: DesignatedPointPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    facility_angle: list[AngleUsePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "facilityAngle",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    facility_distance: list[DistanceIndicationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "facilityDistance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    fix_tolerance_area: SurfacePropertyType2 | None = field(
        default=None,
        metadata={
            "name": "fixToleranceArea",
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
    extension: list[PointReferenceType.Extension] = field(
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
