from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_frame_layout import StFrameLayout

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFrameLayout:
    class Meta:
        name = "CT_FrameLayout"

    val: StFrameLayout = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
