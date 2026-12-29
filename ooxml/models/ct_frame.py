from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_frame_scrollbar import CtFrameScrollbar
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_pixels_measure import CtPixelsMeasure
from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFrame:
    class Meta:
        name = "CT_Frame"

    sz: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    name: CtString2 | None = field(
        default=None,
        metadata={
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
    long_desc: CtRel2 | None = field(
        default=None,
        metadata={
            "name": "longDesc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    source_file_name: CtRel2 | None = field(
        default=None,
        metadata={
            "name": "sourceFileName",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mar_w: CtPixelsMeasure | None = field(
        default=None,
        metadata={
            "name": "marW",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    mar_h: CtPixelsMeasure | None = field(
        default=None,
        metadata={
            "name": "marH",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    scrollbar: CtFrameScrollbar | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_resize_allowed: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noResizeAllowed",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    linked_to_file: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "linkedToFile",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
