from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_bar_dir import StBarDir

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtBarDir:
    class Meta:
        name = "CT_BarDir"

    val: StBarDir = field(
        default=StBarDir.COL,
        metadata={
            "type": "Attribute",
        },
    )
