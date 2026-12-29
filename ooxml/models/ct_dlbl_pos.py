from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_dlbl_pos import StDlblPos

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDlblPos:
    class Meta:
        name = "CT_DLblPos"

    val: StDlblPos = field(
        metadata={
            "type": "Attribute",
        }
    )
