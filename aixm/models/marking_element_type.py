from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_colour_type import CodeColourType
from aixm.models.code_marking_style_type import CodeMarkingStyleType
from aixm.models.elevated_curve_property_type import ElevatedCurvePropertyType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.elevated_surface_property_type import (
    ElevatedSurfacePropertyType,
)
from aixm.models.note_property_type import NotePropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MarkingElementType(AbstractAixmobjectType):
    colour: CodeColourType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    style: CodeMarkingStyleType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent_curve_extent_or_extent_surface_extent_or_extent_location: (
        ElevatedCurvePropertyType
        | ElevatedSurfacePropertyType
        | ElevatedPointPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "extent_curveExtent",
                    "type": ElevatedCurvePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "extent_surfaceExtent",
                    "type": ElevatedSurfacePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "extent_location",
                    "type": ElevatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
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
    extension: list[MarkingElementType.Extension] = field(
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
