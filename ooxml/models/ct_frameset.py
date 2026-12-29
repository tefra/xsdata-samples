from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_frame import CtFrame
from ooxml.models.ct_frame_layout import CtFrameLayout
from ooxml.models.ct_frameset_splitbar import CtFramesetSplitbar
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFrameset:
    class Meta:
        name = "CT_Frameset"

    sz: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    frameset_splitbar: CtFramesetSplitbar | None = field(
        default=None,
        metadata={
            "name": "framesetSplitbar",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    frame_layout: CtFrameLayout | None = field(
        default=None,
        metadata={
            "name": "frameLayout",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    title: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    frameset_or_frame: list[CtFrameset | CtFrame] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "frameset",
                    "type": ForwardRef("CtFrameset"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "frame",
                    "type": CtFrame,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )
