from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_auto_caption import CtAutoCaption

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtAutoCaptions:
    class Meta:
        name = "CT_AutoCaptions"

    auto_caption: list[CtAutoCaption] = field(
        default_factory=list,
        metadata={
            "name": "autoCaption",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_occurs": 1,
        },
    )
