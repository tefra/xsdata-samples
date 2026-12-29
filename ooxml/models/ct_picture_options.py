from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_picture_format import CtPictureFormat
from ooxml.models.ct_picture_stack_unit import CtPictureStackUnit

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPictureOptions:
    class Meta:
        name = "CT_PictureOptions"

    apply_to_front: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "applyToFront",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    apply_to_sides: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "applyToSides",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    apply_to_end: CtBoolean2 | None = field(
        default=None,
        metadata={
            "name": "applyToEnd",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    picture_format: CtPictureFormat | None = field(
        default=None,
        metadata={
            "name": "pictureFormat",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    picture_stack_unit: CtPictureStackUnit | None = field(
        default=None,
        metadata={
            "name": "pictureStackUnit",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
