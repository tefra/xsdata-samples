from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_2 import CtColor2
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_twips_measure_2 import CtTwipsMeasure2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFramesetSplitbar:
    class Meta:
        name = "CT_FramesetSplitbar"

    w: CtTwipsMeasure2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    color: CtColor2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_border: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noBorder",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    flat_borders: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "flatBorders",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
