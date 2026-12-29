from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_auto_captions import CtAutoCaptions
from ooxml.models.ct_caption import CtCaption

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtCaptions:
    class Meta:
        name = "CT_Captions"

    caption: list[CtCaption] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_occurs": 1,
        },
    )
    auto_captions: CtAutoCaptions | None = field(
        default=None,
        metadata={
            "name": "autoCaptions",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
