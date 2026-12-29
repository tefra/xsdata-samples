from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_disp_blanks_as import StDispBlanksAs

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtDispBlanksAs:
    class Meta:
        name = "CT_DispBlanksAs"

    val: StDispBlanksAs = field(
        default=StDispBlanksAs.ZERO,
        metadata={
            "type": "Attribute",
        },
    )
