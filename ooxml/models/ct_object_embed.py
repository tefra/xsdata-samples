from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_object_draw_aspect import StObjectDrawAspect

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtObjectEmbed:
    class Meta:
        name = "CT_ObjectEmbed"

    draw_aspect: StObjectDrawAspect | None = field(
        default=None,
        metadata={
            "name": "drawAspect",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
    prog_id: str | None = field(
        default=None,
        metadata={
            "name": "progId",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    shape_id: str | None = field(
        default=None,
        metadata={
            "name": "shapeId",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    field_codes: str | None = field(
        default=None,
        metadata={
            "name": "fieldCodes",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
