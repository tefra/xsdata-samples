from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_3 import CtColor3
from ooxml.models.st_border_style import StBorderStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtBorderPr:
    class Meta:
        name = "CT_BorderPr"

    color: CtColor3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    style: StBorderStyle = field(
        default=StBorderStyle.NONE,
        metadata={
            "type": "Attribute",
        },
    )
