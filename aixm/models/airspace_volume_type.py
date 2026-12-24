from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.airspace_volume_dependency_property_type import (
    AirspaceVolumeDependencyPropertyType,
)
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.curve_property_type_2 import CurvePropertyType2
from aixm.models.note_property_type import NotePropertyType
from aixm.models.surface_property_type_2 import SurfacePropertyType2
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceVolumeType(AbstractAixmobjectType):
    upper_limit: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "upperLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    upper_limit_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "upperLimitReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    maximum_limit: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "maximumLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    maximum_limit_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "maximumLimitReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lower_limit: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "lowerLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lower_limit_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "lowerLimitReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_limit: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "minimumLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_limit_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "minimumLimitReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    horizontal_projection: SurfacePropertyType2 | None = field(
        default=None,
        metadata={
            "name": "horizontalProjection",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    centreline: CurvePropertyType2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    contributor_airspace: AirspaceVolumeDependencyPropertyType | None = field(
        default=None,
        metadata={
            "name": "contributorAirspace",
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
    extension: list[AirspaceVolumeType.Extension] = field(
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
