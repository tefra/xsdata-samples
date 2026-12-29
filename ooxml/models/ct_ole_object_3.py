from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_object_pr import CtObjectPr
from ooxml.models.st_dv_aspect import StDvAspect
from ooxml.models.st_ole_update import StOleUpdate

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtOleObject3:
    class Meta:
        name = "CT_OleObject"

    object_pr: CtObjectPr | None = field(
        default=None,
        metadata={
            "name": "objectPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    prog_id: str | None = field(
        default=None,
        metadata={
            "name": "progId",
            "type": "Attribute",
        },
    )
    dv_aspect: StDvAspect = field(
        default=StDvAspect.DVASPECT_CONTENT,
        metadata={
            "name": "dvAspect",
            "type": "Attribute",
        },
    )
    link: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ole_update: StOleUpdate | None = field(
        default=None,
        metadata={
            "name": "oleUpdate",
            "type": "Attribute",
        },
    )
    auto_load: bool = field(
        default=False,
        metadata={
            "name": "autoLoad",
            "type": "Attribute",
        },
    )
    shape_id: int = field(
        metadata={
            "name": "shapeId",
            "type": "Attribute",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
