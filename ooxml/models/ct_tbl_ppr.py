from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_hanchor import StHanchor
from ooxml.models.st_vanchor import StVanchor
from ooxml.models.st_xalign import StXalign
from ooxml.models.st_yalign import StYalign

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTblPpr:
    class Meta:
        name = "CT_TblPPr"

    left_from_text: int | str | None = field(
        default=None,
        metadata={
            "name": "leftFromText",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    right_from_text: int | str | None = field(
        default=None,
        metadata={
            "name": "rightFromText",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    top_from_text: int | str | None = field(
        default=None,
        metadata={
            "name": "topFromText",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    bottom_from_text: int | str | None = field(
        default=None,
        metadata={
            "name": "bottomFromText",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    vert_anchor: StVanchor | None = field(
        default=None,
        metadata={
            "name": "vertAnchor",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    horz_anchor: StHanchor | None = field(
        default=None,
        metadata={
            "name": "horzAnchor",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tblp_xspec: StXalign | None = field(
        default=None,
        metadata={
            "name": "tblpXSpec",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tblp_x: int | str | None = field(
        default=None,
        metadata={
            "name": "tblpX",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tblp_yspec: StYalign | None = field(
        default=None,
        metadata={
            "name": "tblpYSpec",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tblp_y: int | str | None = field(
        default=None,
        metadata={
            "name": "tblpY",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
