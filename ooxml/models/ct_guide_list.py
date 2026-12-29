from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_guide import CtGuide

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtGuideList:
    class Meta:
        name = "CT_GuideList"

    guide: list[CtGuide] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
