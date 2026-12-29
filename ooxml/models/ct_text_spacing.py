from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_text_spacing_percent import CtTextSpacingPercent
from ooxml.models.ct_text_spacing_point import CtTextSpacingPoint

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextSpacing:
    class Meta:
        name = "CT_TextSpacing"

    spc_pct_or_spc_pts: CtTextSpacingPercent | CtTextSpacingPoint = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "spcPct",
                    "type": CtTextSpacingPercent,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "spcPts",
                    "type": CtTextSpacingPoint,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
