from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_control_pr import CtControlPr

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtControl3:
    class Meta:
        name = "CT_Control"

    control_pr: CtControlPr | None = field(
        default=None,
        metadata={
            "name": "controlPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    shape_id: int = field(
        metadata={
            "name": "shapeId",
            "type": "Attribute",
        }
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
